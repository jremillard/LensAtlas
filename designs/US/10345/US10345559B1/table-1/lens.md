# Miniature camera lens, 6 elements, 4.294 mm, f/2.2

- lens: US10345559B1/table-1
- source: US10345559B1
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.294
- f_number: 2.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.294 mm at f/2.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2 behind surface 1, as printed in the patent.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Field: image heights up to 3.928.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.864 | 0.474 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 6.168 | 0.084 | air | asphere |
| 3 | 6.134 | 0.392 | 1.6448 / 22.44 | element 2, asphere |
| 4 | 3.097 | 0.344 | air | asphere |
| 5 | 10.081 | 0.634 | 1.5439 / 55.95 | element 3, asphere |
| 6 | -4.995 | 0.274 | air | asphere |
| 7 | -4.741 | 0.362 | 1.7174 / 29.52 | element 4, asphere |
| 8 | -12.643 | 0.283 | air | asphere |
| 9 | 2.672 | 0.566 | 1.5352 / 56.12 | element 5, asphere |
| 10 | -15.488 | 0.805 | air | asphere |
| 11 | -1.347 | 0.278 | 1.7130 / 53.87 | element 6, asphere |
| 12 | -7.872 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 14 | infinity | 0.14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.44956 | 3.3283E-03 | -1.1901E-02 | -1.9822E-02 | 6.5981E-03 | -1.3293E-04 | 1.0963E-02 | -1.6049E-02 |
| 2 | -5.7602 | -1.4646E-01 | 9.4509E-02 | -2.3102E-02 | -2.1667E-02 | 1.363E-02 | 2.8703E-03 | -1.4082E-02 |
| 3 | 11.937 | -1.6964E-01 | 1.7548E-01 | -5.3176E-02 | -1.2681E-02 | 1.5546E-02 | 7.3723E-03 | -1.5806E-02 |
| 4 | 4.6833 | -5.4199E-02 | 7.6146E-02 | -2.9606E-02 | 1.9019E-02 | -2.626E-02 | 4.6596E-02 | -3.0714E-02 |
| 5 | 0 | -5.8253E-02 | -1.1876E-03 | -1.8682E-02 | -2.1393E-02 | 2.8065E-02 | -2.2367E-02 | 1.2989E-02 |
| 6 | -4.5332 | -6.4719E-02 | -2.7113E-02 | 4.8021E-04 | 3.4373E-03 | -1.3039E-02 | 8.9408E-03 | -2.1557E-03 |
| 7 | -57.038 | -1.2263E-01 | 7.1548E-02 | -1.3864E-02 | -1.5711E-04 | 2.4772E-03 | -1.2797E-03 | 1.6181E-04 |
| 8 | 8.8994 | -1.2324E-01 | 6.0183E-02 | -9.7326E-04 | -2.1144E-03 | -3.283E-04 | 1.0964E-04 | -1.3469E-06 |
| 9 | -5.9072 | -5.8538E-02 | 2.765E-03 | -9.4963E-04 | -1.1497E-03 | 5.7407E-04 | -1.8812E-04 | 2.3041E-05 |
| 10 | 0 | 4.0231E-02 | -3.2134E-02 | 9.002E-03 | -1.5464E-03 | 1.7927E-04 | -1.5578E-05 | 9.1183E-07 |
| 11 | -1.6315 | 2.2614E-02 | -1.5564E-02 | 5.8371E-03 | -9.8734E-04 | 8.9947E-05 | -4.232E-06 | 6.9976E-08 |
| 12 | -38.862 | 6.6116E-03 | -8.2022E-03 | 2.6636E-03 | -5.107E-04 | 5.2753E-05 | -2.6645E-06 | 5.75E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.294 | mm | 0.0172 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 15, 16.
