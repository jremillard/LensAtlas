# Miniature camera lens, 7 elements, 1.34 mm, f/2

- lens: US10598907B2/table-3
- source: US10598907B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.34
- f_number: 2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by RAYS OPTICS INC. from the patent "Optical lens". It has 7 elements and 6
aspheric surfaces. The focal length is 1.34 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image: surface 19, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.70 | 0.7 | 1.88 / 40.8 | element 1 |
| 2 | 4.30 | 2.51 | air |  |
| 3 | -25.70 | 0.88 | 1.52 / 55.4 | element 2, asphere |
| 4 | 2.19 | 1.61 | air | asphere |
| 5 | infinity | 2.92 | 1.92 / 18.9 | element 3 |
| 6 | -6.19 | 0.79 | air |  |
| 7 | infinity | 1.29 | air | stop |
| 8 | -17.58 | 1.06 | 1.52 / 55.4 | element 4, asphere |
| 9 | -3.12 | 0.1 | air | asphere |
| 10 | 20.10 | 0.65 | 1.92 / 18.9 | element 5 |
| 11 | 3.00 | 2.99 | 1.77 / 49.6 | element 6 |
| 12 | -4.91 | 0.1 | air |  |
| 13 | -11.23 | 1.9 | 1.52 / 55.4 | element 7, asphere |
| 14 | -7.15 | 0.1 | air | asphere |
| 15 | infinity | 0.21 | 1.51 / 64.1 | filter or cover glass |
| 16 | infinity | 1.27 | air |  |
| 17 | infinity | 0.4 | 1.51 / 64.1 | filter or cover glass |
| 18 | infinity | 0.162826 | air |  |
| 19 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 8.02E-03 | -7.29E-04 | 3.02E-05 | -6.57E-08 | -5.02E-08 | 1.56E-09 |
| 4 | 0 | 1.08E-02 | -1.16E-03 | 1.58E-03 | -7.43E-04 | 1.77E-04 | -2.11E-05 |
| 8 | 0 | 3.74E-03 | 2.05E-04 | -9.32E-04 | 1.34E-04 | 0 | 0 |
| 9 | 0 | 1.33E-02 | -2.96E-04 | -1.31E-04 | -1E-04 | 1.74E-05 | 0 |
| 13 | 0 | 8.69E-03 | -9.65E-04 | -7.23E-05 | -8.1E-07 | 9.25E-07 | 0 |
| 14 | 0 | 1.07E-02 | 2.98E-06 | -4.79E-04 | 5.9E-05 | -2.13E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.34 | mm | 0.0312 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.13 for the last distance. There the rays do not meet: they come together 0.1628
  behind the last surface, and that distance is used here. The printed one may belong to another
  focus setting or be a misprint.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (1.365 mm) can differ a little from the printed one.
