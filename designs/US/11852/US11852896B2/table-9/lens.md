# Camera lens, 7 elements, 19.0095 mm, f/3.16

- lens: US11852896B2/table-9
- source: US11852896B2
- example: Table 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.0095
- f_number: 3.16
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system and
camera module including the same". It has 7 elements and 10 aspheric surfaces. The focal length is
19.0095 mm at f/3.16.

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
- Field: image heights up to 4.202.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5.5 | 1.723 / 29.5 | element 1 |
| 2 | infinity | 5.5 | 1.723 / 29.5 | element 2 |
| 3 | infinity | 3 | air |  |
| 4 | 5.07 | 2.2 | 1.537 / 55.7 | element 3, asphere |
| 5 | -12.96 | 0.065 | air | asphere |
| 6 | 359.79 | 1.151 | 1.621 / 26.0 | element 4, asphere |
| 7 | 3.92 | 1.4 | air | asphere |
| 8 | 4.60 | 1.2 | 1.679 / 19.2 | element 5, asphere |
| 9 | 14.16 | 0.111 | air | asphere |
| 10 | 11.34 | 0.5 | 1.621 / 26.0 | element 6, asphere |
| 11 | 3.07 | 1.5 | air | asphere |
| 12 | 6.98 | 0.899 | 1.547 / 56.1 | element 7, asphere |
| 13 | 30.81 | 8.459 | air | asphere |
| 14 | infinity | 0.21 | 1.519 / 64.2 | filter or cover glass |
| 15 | infinity | 0.762 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -1.68631 | 2.6E-04 | -1E-05 | 0 | 0 | 0 |
| 5 | -3.34166 | 7.5E-04 | -2E-05 | 0 | 0 | 0 |
| 6 | -100 | -1.46E-03 | 1.2E-04 | 0 | 0 | 0 |
| 7 | -0.9279 | -3.25E-03 | 3E-05 | -1E-05 | 0 | 0 |
| 8 | -0.93164 | -2.75E-03 | 1.9E-04 | -1E-05 | 0 | 0 |
| 9 | -5.00987 | -3.02E-03 | 3E-04 | -2E-05 | 0 | 0 |
| 10 | 2.54991 | -2.62E-03 | -5E-05 | 4E-05 | -1E-05 | 0 |
| 11 | -1.09767 | -5.99E-03 | 3.3E-04 | 1E-04 | 2E-05 | -1E-05 |
| 12 | -1.62797 | -5.31E-03 | 1.7E-04 | 6E-05 | 1E-05 | 0 |
| 13 | -22.9438 | -3.83E-03 | -1E-04 | 2E-05 | 1E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.0095 | mm | 0.076 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 75 percent of the aperture meet within 13 micrometers (rms). Rays at the edge of
  the full aperture do not meet: the aspheric terms are printed with few digits or the aperture is
  smaller in use.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
