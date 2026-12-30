# Telephoto lens, 6 elements, 20 mm, f/2.77

- lens: US12823948B2/embodiment-1
- source: US12823948B2
- example: Embodiment 1, in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20
- f_number: 2.77
- half_field_deg: 11.3
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 6 elements and 11 aspheric surfaces. The focal length is 20 mm at f/2.77, with a half field of
11.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 9.37 | 1.306 | 1.535 / 55.7 | element 1, asphere |
| 3 | 15.813 | 1.427 | air | asphere |
| 4 | infinity | 3 | 1.717 / 29.5 |  |
| 5 | infinity | 3 | 1.717 / 29.5 |  |
| 6 | infinity | 2.631 | air |  |
| 7 | 4.477 | 1.798 | 1.535 / 55.7 | element 2, asphere |
| 8 | -19.553 | 0.279 | air | asphere |
| 9 | -14.215 | 0.682 | 1.614 / 25.9 | element 3, asphere |
| 10 | 3.875 | 0.538 | air | asphere |
| 11 | 24.202 | 1.792 | 1.544 / 56 | element 4, asphere |
| 12 | 22.906 | 0.287 | air | asphere |
| 13 | 26.648 | 1.565 | 1.66 / 20.4 | element 5, asphere |
| 14 | -6.815 | 0.131 | air | asphere |
| 15 | -132.954 | 1.237 | 1.639 / 23.5 | element 6, asphere |
| 16 | 9.611 | 5.392 | air | asphere |
| 17 | infinity | 0.21 | 1.518 / 64.2 |  |
| 18 | infinity | 2.309 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.78 | 1.08E-03 | 5.18E-05 | -7.61E-06 | 5.04E-07 | 2.36E-08 | -5.48E-09 | 3.38E-10 |
| 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | 0.88 | -1.45E-03 | -7.86E-05 | -6.52E-05 | 3.68E-05 | -1.41E-05 | 3.2E-06 | -4.25E-07 |
| 8 | -4.52 | 4.6E-03 | -1.7E-03 | 8.27E-04 | -3.69E-04 | 1.21E-04 | -2.53E-05 | 3.12E-06 |
| 9 | -0.0651 | -1.25E-04 | 6.04E-05 | 1.16E-05 | 2.13E-06 | 0 | 0 | 0 |
| 10 | -1.12 | -5.62E-03 | 2.4E-03 | -1.58E-03 | 1.09E-03 | -5.18E-04 | 1.56E-04 | -2.73E-05 |
| 11 | 49 | 3.65E-04 | 3.41E-05 | 1.23E-05 | 1.16E-05 | -8.39E-07 | 0 | 0 |
| 12 | 75.3 | 8.54E-04 | 4.51E-04 | 2.59E-05 | -2.61E-05 | 0 | 0 | 0 |
| 13 | -10.5 | 1.51E-04 | 1.43E-03 | -1.93E-04 | -1E-05 | 3.88E-06 | -3.35E-07 | 1.39E-08 |
| 14 | -0.57 | 2.99E-03 | -1.57E-04 | -1.85E-04 | 1.4E-06 | 3.58E-06 | 1.89E-07 | -8.85E-08 |
| 15 | 0 | -3.46E-03 | -1.19E-03 | -2.09E-04 | 2.78E-05 | -7.81E-07 | 0 | 0 |
| 16 | 8.43 | -7.28E-03 | -3.78E-04 | -2E-05 | 1.33E-05 | -1.27E-06 | 0 | 0 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -9.19E-12 | 8.88E-14 |
| 7 | 2.85E-08 | -7.28E-10 |
| 8 | -2.02E-07 | 5.28E-09 |
| 10 | 2.57E-06 | -1E-07 |
| 13 | -2.85E-10 | 2.35E-12 |
| 14 | 6.28E-09 | -1.38E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20 | mm | 0.08 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful:** the patent prints 0 for the conic constant and all aspheric terms of surface 3. With
  this table the image of a point is about 0.08 mm wide per mm of focal length. The second
  embodiment, a nearly equal lens, prints a full set of terms for surface 3, and with those the
  error on the axis falls to about a tenth over 70 % of the aperture. So the numbers of surface 3
  are missing in the patent. The table keeps the printed zeros.
