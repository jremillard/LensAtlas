# Miniature camera lens, 5 elements, 1.8143 mm

- lens: US11009681B2/table-5
- source: US11009681B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8143
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sintai Optical (Shenzhen) Co., Ltd. from the patent "Photographing lens".
It has 5 elements and 5 aspheric surfaces. The focal length is 1.8143 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 1.7.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.003 | 0.996 | 1.74 / 52 | element 1 |
| 2 | 2.721 | 1.602 | air |  |
| 3 | -187.88 | 3.283 | 1.65 / 19 | element 2, asphere |
| 4 | 59.08 | 2.119 | air | asphere |
| 5 | 4.979 | 3.282 | 1.63 / 60 | element 3 |
| 6 | -4.979 | 0.219 | air |  |
| 7 | infinity | -0.089 | air |  |
| 8 | 3.45 | 1.628 | 1.54 / 55 | element 4, asphere |
| 9 | -2.594 | 0.082 | air |  |
| 10 | -5.665 | 0.417 | 1.63 / 23 | element 5, asphere |
| 11 | 2.632 | 1.095 | air | asphere |
| 12 | infinity | 0.21 | 1.52 / 54.5 | filter or cover glass |
| 13 | infinity | 0.53 | air |  |
| 14 | infinity | 0.4 | 1.5 / 64.2 | filter or cover glass |
| 15 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -1.382E-03 | -5.94E-05 | -2.04E-05 | 1.329E-05 | -1.48E-06 |
| 4 | -3.239 | 2.611E-03 | -5.595E-04 | 4.714E-04 | -9.447E-05 | 8.522E-06 |
| 8 | -0.32 | -6.592E-04 | -3.8E-02 | 5.5E-02 | -4.4E-02 | 1.3E-02 |
| 10 | 4.844 | -4.5E-02 | 4.7E-02 | -1.3E-02 | -6.034E-04 | 8.925E-04 |
| 11 | -0.475 | -4.7E-02 | 6.1E-02 | -5.5E-02 | 4.3E-02 | -1.5E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8143 | mm | 0.00726 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.523 for 1.52 / 54.5 the focal length is
  1.816 mm and the rays meet; with the printed ones it is 1.816 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
