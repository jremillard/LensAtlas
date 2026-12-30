# Miniature camera lens, 6 elements, 3.2 mm

- lens: US11686920B2/table-14
- source: US11686920B2
- example: Table 13, TABLE-US-00014 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Image capturing lens
system". It has 6 elements and 10 aspheric surfaces. The focal length is 3.2 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.895 | 0.469 | 1.5348 / 55.72 | element 1, asphere |
| 2 | 1.803 | 1.641 | air | asphere |
| 3 | 20 | 1 | 1.6612 / 20.35 | element 2, asphere |
| 4 | 100.599 | 0.16 | air | asphere |
| 5 | infinity | 0.1 | air | stop |
| 6 | -13.344 | 2.05 | 1.755 / 52.3 | element 3 |
| 7 | -3.323 | 0.1 | air |  |
| 8 | 12.068 | 1.108 | 1.5348 / 55.72 | element 4, asphere |
| 9 | -21.107 | 0.63 | air | asphere |
| 10 | -12.915 | 0.445 | 1.6612 / 20.35 | element 5, asphere |
| 11 | 5.266 | 0.1 | air | asphere |
| 12 | 3.565 | 1.623 | 1.5348 / 55.72 | element 6, asphere |
| 13 | -7.933 | 0.5 | air | asphere |
| 14 | infinity | 0.4 | 1.5168 / 64.17 | filter or cover glass |
| 15 | infinity | 0.1 | air |  |
| 16 | infinity | 0.4 | 1.5168 / 64.17 | filter or cover glass |
| 17 | infinity | 3.193 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -2.362E-03 | 7.1E-05 | 0 |
| 2 | -0.070237 | -2.7E-05 | -9.37E-04 | 0 |
| 3 | -1.91777 | 2.35E-04 | -8.9E-05 | 2.74E-04 |
| 4 | 0.92986 | 6.087E-03 | 1.455E-03 | 1.22E-04 |
| 8 | -54.81723 | -5.22E-03 | 1.73E-04 | -8E-06 |
| 9 | 22.549235 | -2.7239E-02 | 2.578E-03 | -1.53E-04 |
| 10 | 6.951181 | -9.539E-03 | 1.36E-04 | 0 |
| 11 | -25.81716 | 7.946E-03 | -1.059E-03 | 4.2E-05 |
| 12 | -8.669333 | -1.414E-03 | 3.79E-04 | -1.4E-05 |
| 13 | -24.61728 | -5.844E-03 | 1.7E-04 | 2E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.2 | mm | 0.0128 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
