# Telephoto lens, 7 elements, 19.05 mm, f/3.16

- lens: US11852896B2/table-3
- source: US11852896B2
- example: Table 3, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.05
- f_number: 3.16
- half_field_deg: 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system and
camera module including the same". It has 7 elements and 10 aspheric surfaces. The focal length is
19.05 mm at f/3.16, with a half field of 11.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 3.16 (focal length divided by entrance pupil diameter).
- Half field: 11.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 6 | 1.723 / 29.5 | element 1 |
| 2 | infinity | 4 | 1.723 / 29.5 | element 2 |
| 3 | infinity | 2.35 | air |  |
| 4 | 4.65 | 2.277 | 1.537 / 55.7 | element 3, asphere |
| 5 | -11.59 | 0.129 | air | asphere |
| 6 | -10.71 | 0.3 | 1.621 / 26.0 | element 4, asphere |
| 7 | 4.75 | 0.815 | air | asphere |
| 8 | 8.02 | 1.466 | 1.679 / 19.2 | element 5, asphere |
| 9 | 51.79 | 0.063 | air | asphere |
| 10 | 5.63 | 1.119 | 1.621 / 26.0 | element 6, asphere |
| 11 | 4.20 | 2.809 | air | asphere |
| 12 | 4.62 | 0.506 | 1.547 / 56.1 | element 7, asphere |
| 13 | 4.65 | 5.563 | air | asphere |
| 14 | infinity | 0.21 | 1.519 / 64.2 | filter or cover glass |
| 15 | infinity | 3.034 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.63551 | 2.8E-04 | 1E-05 | 0 | 0 |
| 5 | 0 | 2E-03 | 2E-05 | -2E-05 | 0 |
| 6 | 0 | 9.1E-04 | 1E-04 | -3E-05 | 0 |
| 7 | 0 | -3.02E-03 | 3E-05 | -1E-05 | 0 |
| 8 | 0 | 6E-05 | 0 | -2E-05 | 0 |
| 9 | 0 | -2.66E-03 | 3E-05 | -2E-05 | 0 |
| 10 | 0 | -6.43E-03 | -3.3E-04 | 5E-05 | 0 |
| 11 | 0 | -3.19E-03 | -1.7E-04 | 8E-05 | -1E-05 |
| 12 | 0 | -7.63E-03 | 3.3E-04 | 5E-05 | 0 |
| 13 | 0 | -7.94E-03 | 3.7E-04 | 3E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.05 | mm | 0.0762 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 75 percent of the aperture meet within 17 micrometers (rms). Rays at the edge of
  the full aperture do not meet: the aspheric terms are printed with few digits or the aperture is
  smaller in use.
