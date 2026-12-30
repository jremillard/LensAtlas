# Miniature camera lens, 4 elements, 6.9 mm

- lens: US10838172B2/table-1
- source: US10838172B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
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
device, and image forming method". It has 4 elements and 8 aspheric surfaces. The focal length is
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
| 1 | 1.328 | 0.603 | 1.534 / 55.7 | element 1, asphere |
| 2 | 6.817 | 0.226 | air | asphere |
| 3 | -319.518 | 0.212 | 1.658 / 21.5 | element 2, asphere |
| 4 | 3.313 | 2.72 | air | asphere |
| 5 | -2.050 | 0.3 | 1.547 / 56.1 | element 3, asphere |
| 6 | 16.110 | 0.109 | air | asphere |
| 7 | 6.189 | 0.828 | 1.658 / 21.5 | element 4, asphere |
| 8 | 20.000 | 0.03 | air | asphere |
| 9 | infinity | 0.11 | 1.517 / 64.2 | filter or cover glass |
| 10 | infinity | 0.52 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 6.11E-04 | 3.01E-02 | 1.05E-02 | -2.63E-02 | 3.78E-02 | 0 | 0 |
| 2 | -3.52 | 6.52E-02 | 2.89E-02 | 4.75E-02 | -8.15E-02 | 0 | 0 | 0 |
| 3 | -4.61E+25 | 1.93E-01 | -8.94E-03 | -2E-01 | 7.59E-03 | -9.36E-03 | 1.12E-02 | 0 |
| 4 | 9.4 | 2E-01 | 3.71E-02 | -9.79E-02 | -4.98E-01 | 7.04E-01 | 0 | 0 |
| 5 | 0.919 | 2.08E-02 | -5.32E-02 | 1.22E-02 | 1.43E-03 | 3.72E-03 | -2.09E-03 | 0 |
| 6 | -9700 | -3.14E-02 | -2.14E-03 | -6.93E-05 | 7.82E-05 | 8.49E-05 | -3.19E-05 | 0 |
| 7 | -306 | -7.04E-02 | 6.2E-02 | -2.85E-02 | 7.53E-03 | -1.15E-03 | 9.53E-05 | -3.3E-06 |
| 8 | 0 | -1.49E-01 | 8.11E-02 | -2.4E-02 | 3.9E-03 | -3.24E-04 | 1.08E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.9 | mm | 0.0276 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
