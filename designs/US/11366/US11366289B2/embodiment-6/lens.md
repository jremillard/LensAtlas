# Miniature camera lens, 7 elements, 5.17 mm, f/1.42

- lens: US11366289B2/embodiment-6
- source: US11366289B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.24
- f_number: 1.42
- half_field_deg: 39.72
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 14 aspheric surfaces. The focal length is 5.24 mm at f/1.42, with a
half field of 39.72 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.72 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1384 | air | 0 in the patent, stop |
| 2 | 3.2848 | 0.2817 | 1.57 / 37.32 | 1 in the patent, element 1, asphere |
| 3 | 3.1077 | 0.2187 | air | 2 in the patent, asphere |
| 4 | 3.0976 | 0.8796 | 1.55 / 56.11 | 3 in the patent, element 2, asphere |
| 5 | -16.2613 | 0.0509 | air | 4 in the patent, asphere |
| 6 | 2.9433 | 0.3076 | 1.68 / 19.25 | 5 in the patent, element 3, asphere |
| 7 | 1.9752 | 0.8368 | air | 6 in the patent, asphere |
| 8 | -18.8109 | 0.7157 | 1.55 / 56.11 | 7 in the patent, element 4, asphere |
| 9 | -3.8991 | 0.4186 | air | 8 in the patent, asphere |
| 10 | -1.7505 | 0.4348 | 1.68 / 19.25 | 9 in the patent, element 5, asphere |
| 11 | -2.4045 | 0.05 | air | 10 in the patent, asphere |
| 12 | 2.4516 | 0.5839 | 1.55 / 56.11 | 11 in the patent, element 6, asphere |
| 13 | 2.6596 | 0.4297 | air | 12 in the patent, asphere |
| 14 | 1.5429 | 0.5662 | 1.54 / 55.74 | 13 in the patent, element 7, asphere |
| 15 | 1.3529 | 0.4859 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.52 / 64.17 | 15 in the patent |
| 17 | infinity | 0.8401 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.3105 | -2.058E-02 | -1.1523E-02 | 5.535E-03 | 1.5425E-03 | -4.913E-03 | 3.4311E-03 | -1.1596E-03 |
| 3 | -0.79 | -3.4565E-02 | -2.4297E-02 | 1.7492E-02 | -6.4382E-03 | 3.182E-04 | 1.1392E-03 | -5.7645E-04 |
| 4 | 0.2612 | -6.8168E-03 | -1.4344E-02 | 5.0663E-03 | 5.3746E-04 | -1.6784E-03 | 1.189E-03 | -4.4904E-04 |
| 5 | 47.7738 | -6.093E-03 | 1.9669E-02 | -3.3349E-02 | 2.7365E-02 | -1.4307E-02 | 4.9583E-03 | -1.1041E-03 |
| 6 | 0.1093 | -6.6545E-02 | 3.8148E-02 | -2.9907E-02 | 1.5627E-02 | -4.0923E-03 | -2.0777E-04 | 4.7268E-04 |
| 7 | 0.007 | -7.1687E-02 | 2.736E-02 | -9.4334E-03 | -4.0817E-03 | 7.571E-03 | -4.8498E-03 | 1.6731E-03 |
| 8 | 98.4454 | -2.1241E-02 | 8.9087E-03 | -1.9629E-02 | 2.2011E-02 | -1.5369E-02 | 6.4365E-03 | -1.5078E-03 |
| 9 | -0.0258 | -3.5283E-02 | 6.4414E-03 | 5.196E-03 | -1.3132E-02 | 1.2165E-02 | -6.2531E-03 | 1.8666E-03 |
| 10 | -0.9018 | 1.5049E-03 | 2.2814E-02 | -1.9146E-02 | 1.0893E-02 | -3.8744E-03 | 9.2673E-04 | -1.4683E-04 |
| 11 | -0.5506 | -3.3983E-02 | 4.157E-02 | -2.729E-02 | 1.2625E-02 | -3.9516E-03 | 8.2241E-04 | -1.0568E-04 |
| 12 | -1.1675 | -3.3705E-02 | 1.9015E-02 | -1.2206E-02 | 4.5166E-03 | -1.1573E-03 | 2.025E-04 | -2.2343E-05 |
| 13 | -1.5396 | -2.2924E-02 | 1.9923E-02 | -1.1107E-02 | 3.2668E-03 | -5.8455E-04 | 6.6794E-05 | -4.7762E-06 |
| 14 | -1.0949 | -1.5393E-01 | 4.57E-02 | -1.0267E-02 | 1.9201E-03 | -2.7047E-04 | 2.6E-05 | -1.5843E-06 |
| 15 | -1.0381 | -1.4703E-01 | 4.533E-02 | -1.1103E-02 | 1.9763E-03 | -2.4618E-04 | 2.0755E-05 | -1.1142E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.9826E-04 | -1.3781E-05 |
| 3 | 1.1934E-04 | -9.351E-06 |
| 4 | 8.5373E-05 | -6.4351E-06 |
| 5 | 1.4281E-04 | -8.1519E-06 |
| 6 | -1.2268E-04 | 1.0756E-05 |
| 7 | -3.0574E-04 | 2.3059E-05 |
| 8 | 1.5802E-04 | -2.66E-06 |
| 9 | -3.0525E-04 | 2.1153E-05 |
| 10 | 1.3691E-05 | -5.5971E-07 |
| 11 | 7.4081E-06 | -2.1406E-07 |
| 12 | 1.3795E-06 | -3.609E-08 |
| 13 | 1.9342E-07 | -3.3548E-09 |
| 14 | 5.4761E-08 | -8.1277E-10 |
| 15 | 3.3932E-08 | -4.4212E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.24 | mm | 0.0776 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. That makes the calculated focal length 1.2 %
  short (5.178 instead of 5.24 mm). With the usual indices of these plastics, 1.546 for 1.55 and
  1.666 for 1.67, it is 5.239 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
