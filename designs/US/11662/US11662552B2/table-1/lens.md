# Telephoto lens, 7 elements, 15.5 mm, f/2.96

- lens: US11662552B2/table-1
- source: US11662552B2
- example: Table 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.5
- f_number: 2.96
- half_field_deg: 8.93
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 7 elements and 10 aspheric surfaces. The focal length is 15.5 mm at f/2.96, with a half field of
8.93 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 2.96 (focal length divided by entrance pupil diameter).
- Half field: 8.93 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.25 | 1.723 / 29.50 | element 1 |
| 2 | infinity | 2.25 | 1.723 / 29.50 | element 2 |
| 3 | infinity | 1.32 | air |  |
| 4 | 4.172 | 2.262939 | 1.537 / 55.65 | element 3, asphere |
| 5 | -5.486 | 0.03 | air | asphere |
| 6 | -7.809 | 1.023728 | 1.621 / 25.96 | element 4, asphere |
| 7 | 3.320 | 0.311996 | air | asphere |
| 8 | 5.461 | 1.860203 | 1.679 / 19.24 | element 5, asphere |
| 9 | -62.307 | 0.999982 | air | asphere |
| 10 | -7.500 | 0.652353 | 1.621 / 25.96 | element 6, asphere |
| 11 | -20.523 | 0.036444 | air | asphere |
| 12 | 13.646 | 0.943852 | 1.547 / 56.11 | element 7, asphere |
| 13 | 6.769 | 1 | air | asphere |
| 14 | infinity | 0.7 | 1.723 / 29.50 | filter or cover glass |
| 15 | infinity | 0.7 | 1.723 / 29.50 | filter or cover glass |
| 16 | infinity | 1 | air |  |
| 17 | infinity | 0.11 | air |  |
| 18 | infinity | 3.384 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -0.761 | 6.62E-04 | 8.6E-05 | -3E-06 | 1E-06 | -1.14E-07 |
| 5 | 0 | 4.55E-03 | -1.5E-04 | -1.6E-05 | 3E-06 | -1.36E-07 |
| 6 | 0 | -2.46E-03 | 4.41E-04 | -4.7E-05 | 6E-06 | -2.89E-07 |
| 7 | 0 | -1.45E-02 | 1.79E-03 | -5E-04 | 8.6E-05 | -1.3E-05 |
| 8 | 0 | -8.32E-03 | 2.58E-03 | -7.44E-04 | 1.02E-04 | -1.4E-05 |
| 9 | 0 | -8.68E-03 | 3.34E-03 | -1.25E-03 | 1.59E-04 | -7E-06 |
| 10 | 0 | 1.55E-02 | -3.86E-03 | -1.73E-03 | 3.92E-04 | -1.7E-05 |
| 11 | 0 | 2.12E-02 | -4E-03 | 1.44E-04 | 3.32E-04 | -1.13E-04 |
| 12 | 0 | -2.45E-02 | 3.35E-03 | 2.2E-03 | -4.85E-04 | -3.9E-05 |
| 13 | 0 | -2.48E-02 | 5.47E-03 | -6.46E-04 | -2E-05 | 1.1E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.5 | mm | 0.062 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 8.93 deg | 2.48 | mm | 0.0496 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
