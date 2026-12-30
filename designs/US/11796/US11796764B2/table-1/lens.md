# Camera lens, 7 elements, 38 mm, f/3.23

- lens: US11796764B2/table-1
- source: US11796764B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 38
- f_number: 3.23
- half_field_deg: 18.46
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Camera module with telephoto
imaging including three lenses of +-+, four lenses of +--+, or five lenses of +-+-+ or +--+-
refractive powers". It has 7 elements and 10 aspheric surfaces. The focal length is 38 mm at f/3.23,
with a half field of 18.46 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 3.23 (focal length divided by entrance pupil diameter).
- Half field: 18.46 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | infinity | 6.3 | 1.723 / 29.5 | element 1 |
| 3 | infinity | 6.3 | 1.723 / 29.5 | element 2 |
| 4 | infinity | 9 | air |  |
| 5 | 10.139 | 4.328 | 1.537 / 55.7 | element 3, asphere |
| 6 | -24.808 | 0.1 | air | asphere |
| 7 | infinity | 2.346 | 1.621 / 26.0 | element 4, asphere |
| 8 | 7.781 | 3.264 | air | asphere |
| 9 | 9.127 | 2.445 | 1.679 / 19.2 | element 5, asphere |
| 10 | 29.427 | 0.198 | air | asphere |
| 11 | 22.923 | 1.159 | 1.621 / 26.0 | element 6, asphere |
| 12 | 6.130 | 2.132 | air | asphere |
| 13 | 14.307 | 1.029 | 1.547 / 56.1 | element 7, asphere |
| 14 | 58.747 | 3.318 | air | asphere |
| 15 | infinity | 0 | air | second prism (see the notes) |
| 16 | infinity | 6.3 | air | second prism, in air |
| 17 | infinity | 6.3 | air | second prism, in air |
| 18 | infinity | 1 | air |  |
| 19 | infinity | 0.21 | 1.519 / 64.2 | filter or cover glass |
| 20 | infinity | 2.144 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | -0.6856 | 3.2923E-05 | -1.496E-07 | -3.6045E-09 | -7.2078E-11 | -4.5249E-12 | 2.5488E-14 | -1.1182E-15 | -6.9351E-17 | -1.5714E-18 |
| 6 | -2.2664 | 9.3697E-05 | -5.689E-07 | -1.1178E-08 | -2.973E-10 | -7.7777E-12 | -3.187E-13 | -5.8554E-15 | -8.4695E-17 | 6.1814E-18 |
| 7 | 0 | -1.8235E-04 | 3.7153E-06 | -1.8196E-08 | -2.6087E-10 | -1.6655E-11 | -2.9717E-13 | -2.3168E-15 | 2.4692E-17 | 6.1489E-18 |
| 8 | 0.071908 | -4.0643E-04 | 8.7645E-07 | -7.6931E-08 | 3.7457E-09 | -5.1179E-11 | -2.9616E-12 | -3.6675E-14 | -1.414E-15 | -6.2653E-17 |
| 9 | 0.066624 | -3.4314E-04 | 6.004E-06 | -5.6471E-08 | -1.3302E-09 | 9.4807E-11 | 2.5486E-14 | -7.18E-14 | -1.6552E-14 | 1.6964E-16 |
| 10 | -3.917 | -3.7672E-04 | 9.6172E-06 | -1.7071E-07 | -5.2749E-10 | -1.1509E-10 | -1.9832E-11 | -8.8397E-13 | 2.5981E-15 | 8.7574E-16 |
| 11 | 3.4965 | -3.2773E-04 | -1.7493E-06 | 2.7021E-07 | -1.4153E-08 | -1.9853E-10 | -2.636E-11 | -1.0944E-12 | 9.9003E-15 | 1.8211E-15 |
| 12 | -0.09703 | -7.489E-04 | 1.0657E-05 | 7.9532E-07 | 2.8211E-08 | -4.2341E-09 | -4.8315E-12 | 2.5693E-12 | 1.3739E-13 | -3.3511E-15 |
| 13 | -0.70889 | -6.6756E-04 | 5.2247E-06 | 4.9932E-07 | 2.1551E-08 | 5.2141E-10 | -9.6339E-11 | -4.537E-13 | -2.0918E-12 | 2.007E-13 |
| 14 | -10.569 | -4.7328E-04 | -3.075E-06 | 1.353E-07 | 1.1652E-08 | -5.5284E-10 | -5.7823E-10 | 5.9639E-11 | 5.9679E-13 | -1.1348E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 38 | mm | 0.152 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 1.723 / 29.5 for the second prism (surfaces 16 and 17). With glass there the rays
  meet 7.41 behind the last surface instead of the printed 2.144; with air they meet within 0.04 of
  the printed place, in both examples. The printed total length and back focal length hold the
  printed distances. So the path in the second prism is given here as air, like for a mirror.
