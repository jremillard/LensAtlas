# Miniature camera lens, 5 elements, 6.9 mm

- lens: US10838172B2/table-5
- source: US10838172B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.9
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly,
device, and image forming method". It has 5 elements and 10 aspheric surfaces. The focal length is
6.9 mm, with a half field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.386 | 0.748 | 1.534 / 55.7 | element 1, asphere |
| 2 | 22.580 | 0.03 | air | asphere |
| 3 | 10.725 | 0.2 | 1.658 / 21.5 | element 2, asphere |
| 4 | 2.637 | 1.274 | air | asphere |
| 5 | -95.347 | 0.28 | 1.547 / 56.1 | element 3, asphere |
| 6 | 4.140 | 1.347 | air | asphere |
| 7 | -4.096 | 0.3 | 1.547 / 56.1 | element 4, asphere |
| 8 | 5.645 | 0.03 | air | asphere |
| 9 | 6.194 | 0.801 | 1.642 / 23.9 | element 5, asphere |
| 10 | -122.875 | 0.03 | air | asphere |
| 11 | infinity | 0.11 | 1.517 / 64.2 | filter or cover glass |
| 12 | infinity | 0.52 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.55E-04 | 4.32E-03 | 1.35E-02 | -1.62E-02 | 9.43E-03 | 0 | 0 |
| 2 | -519 | 5.11E-02 | -1.76E-02 | 3.9E-02 | -1.92E-02 | 0 | 0 | 0 |
| 3 | 24.3 | 1.75E-02 | 2.34E-02 | 2.75E-03 | 2.09E-03 | 7.39E-03 | -6.3E-03 | 0 |
| 4 | -0.31 | 2.83E-02 | 3.33E-02 | 1.73E-01 | -3.31E-01 | 3.14E-01 | 0 | 0 |
| 5 | -2.11E+16 | -1.88E-01 | 2.03E-02 | -3.47E-02 | 7.33E-02 | -5.07E-02 | 0 | 0 |
| 6 | 4.57 | -1.38E-01 | 4.4E-02 | 8.8E-03 | 5.13E-04 | -2.77E-03 | 0 | 0 |
| 7 | 1.07 | -9.08E-03 | -3.09E-02 | 1.62E-02 | -2.74E-03 | 1.92E-04 | -6.76E-06 | 0 |
| 8 | -57.8 | -2.98E-02 | 1.61E-03 | -1E-03 | 1.43E-04 | 1.22E-05 | -4.91E-06 | 0 |
| 9 | -74.8 | -7.26E-02 | 6.26E-02 | -2.85E-02 | 7.53E-03 | -1.15E-03 | 9.54E-05 | -3.38E-06 |
| 10 | -1.29E+26 | -1.36E-01 | 7.77E-02 | -2.35E-02 | 3.92E-03 | -3.26E-04 | 1.03E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.9 | mm | 0.0276 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
