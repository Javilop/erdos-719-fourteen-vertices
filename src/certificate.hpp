// Independent check of a witness on the original graph6 line.
// No search, mutation of the graph or vertex-cover oracle is used here.
#pragma once
#include <array>
#include <bit>
#include <string>
namespace certificate {
using Matching = std::array<unsigned, 6>; // vertex masks for at most six edges
struct Proof {
  Matching first{}, second{};
  int h = 0, j = 0;
  unsigned firstCover = 0, secondCover = 0;
};
inline unsigned edge(int x, int y) { return (1u << x) | (1u << y); }
inline bool legal(const Matching &m, int size, unsigned universe,
                  unsigned &vertices) {
  if (size < 0 || size > 6)
    return false;
  vertices = 0;
  for (int i = 0; i < size; i++) {
    if (std::popcount(m[i]) != 2 || (m[i] & ~universe) || (m[i] & vertices))
      return false;
    vertices |= m[i];
  }
  return true;
}
inline bool among(unsigned x, const Matching &m, int size) {
  for (int i = 0; i < size; i++)
    if (m[i] == x)
      return true;
  return false;
}
// Largest threshold in the stated table at which the graph is too small.
// 0 denotes the unconditional lower bound, -1 means no assertion.
inline int demand(int q, int m, int md) {
  if (q < 5 || q > 12 || md < 2)
    return -1;
  if (m < q + 3 || (q >= 6 && q <= 11 && m < q + 5))
    return 0;
  if (q == 12) {
    if (m < 21)
      return 3;
    return md >= 3 && m < 24 ? 1 : -1;
  }
  if (q >= 9 && m < 2 * q - 4)
    return 5;
  if (m < 2 * q - 2)
    return 4;
  if (q >= 6 && m < 2 * q - 1)
    return 3;
  return m < 2 * q ? 2 : -1;
}
inline bool verify(const std::string &line, const Proof &p, int expectedOrder,
                   int expectedDegree, int upper) {
  int q = expectedOrder;
  if (q < 5 || q > 12 || line.size() != 1 + (q * (q - 1) + 11u) / 12u ||
      line.front() != 63 + q)
    return false;
  unsigned full = (1u << q) - 1, u, v;
  if (!legal(p.first, p.h, full, u) || !legal(p.second, p.j, full, v) ||
      p.j < 1)
    return false;
  if (((p.firstCover | p.secondCover) & ~full) ||
      std::popcount(p.firstCover) > p.h + 2 ||
      std::popcount(p.secondCover) > p.j)
    return false;
  int found1 = 0, found2 = 0, e = 0;
  std::array<int, 12> degree{};
  for (int y = 1; y < q; y++) {
    for (int x = 0; x < y; x++) {
      int index = y * (y - 1) / 2 + x;
      int b = line[1 + index / 6] - 63;
      if (b < 0 || b > 63)
        return false;
      if (!(b & (32 >> (index % 6))))
        continue;
      ++e;
      ++degree[x];
      ++degree[y];
      unsigned a = edge(x, y);
      if (among(a, p.first, p.h)) {
        found1++;
        continue;
      }
      // Every remaining edge meets the first matching and its cover.
      if (p.h && (!(a & u) || !(a & p.firstCover)))
        return false;
      if (among(a, p.second, p.j)) {
        found2++;
        continue;
      }
      if ((a & v) && !(a & p.secondCover))
        return false;
    }
  }
  if (found1 != p.h || found2 != p.j || e > upper)
    return false;
  int md = q;
  for (int i = 0; i < q; i++)
    if (md > degree[i])
      md = degree[i];
  if (md < expectedDegree)
    return false;
  int a = demand(q, e, md);
  if (a < 0)
    return false;
  if (!p.h)
    return true;
  return a > 0 && p.h >= a - 1 && p.j >= a;
}
} // namespace certificate
