# Miniature camera lens, 6 elements, 4.32 mm

- lens: US10234656B2/table-4
- source: US10234656B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.32
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by HON HAI PRECISION INDUSTRY CO., LTD. from the patent "Camera lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.32 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 6.
- Image: surface 13, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.89 | 0.49 | 1.54 / 56.0 | element 1, asphere |
| 2 | 6.34 | 0.3 | air | asphere |
| 3 | -9.33 | 0.48 | 1.54 / 56.0 | element 2, asphere |
| 4 | -2.14 | 0.04 | air | asphere |
| 5 | -35.57 | 0.25 | 1.64 / 22.4 | element 3, asphere |
| 6 | 3.79 | 0.55 | air | asphere |
| 7 | -2.27 | 0.44 | 1.64 / 22.4 | element 4, asphere |
| 8 | -2.11 | 0.05 | air | asphere |
| 9 | 3.20 | 0.57 | 1.64 / 23.3 | element 5, asphere |
| 10 | 2.76 | 0.35 | air | asphere |
| 11 | 3.11 | 0.63 | 1.53 / 56.1 | element 6, asphere |
| 12 | 1.70 | 1.044779 | air | asphere |
| 13 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.3 | -1.7E-03 | -2.86E-02 | 2.59E-02 | -2.79E-02 |
| 2 | 1.79 | -3.01E-02 | -3.64E-03 | -3.63E-02 | 1.22E-02 |
| 3 | 0 | -3.08E-02 | -1.8E-02 | -1.81E-02 | 8.27E-03 |
| 4 | -1.35 | -1.97E-02 | -5.78E-02 | 3.48E-02 | -1.33E-02 |
| 5 | 0 | -1.563E-01 | 8.18E-04 | 1.57E-02 | 1.46E-02 |
| 6 | 8.09 | -1.491E-01 | 4.13E-02 | -2.64E-02 | 1.46E-02 |
| 7 | -0.19 | 1.54E-01 | -4.96E-02 | 3.45E-03 | -1.1E-03 |
| 8 | -0.89 | 3.58E-02 | 2.62E-02 | -9.54E-03 | 5.6E-04 |
| 9 | -1.33 | -1.09E-01 | 1.94E-02 | -5.84E-03 | 8.4E-04 |
| 10 | -3.99 | -8.09E-02 | 1.25E-02 | -2.67E-03 | 2.95E-04 |
| 11 | -33.6 | -1.15E-01 | 1.68E-02 | 3.38E-04 | -1.31E-04 |
| 12 | -8.87 | -5.86E-02 | 1.06E-02 | -9.2E-04 | 2.03E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.32 | mm | 0.0864 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.21 for the last distance. There the rays do not meet: they come together 1.0448
  behind the last surface, and that distance is used here. The printed one may belong to another
  focus setting or be a misprint.
- The patent rounds the indices to two decimals. With 1.544 for 1.54 / 56.0 the focal length is
  4.327 mm and the rays meet; with the printed ones it is 4.398 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
