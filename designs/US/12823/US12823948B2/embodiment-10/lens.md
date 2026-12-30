# Camera lens, 6 elements, 16.57 mm, f/2.25

- lens: US12823948B2/embodiment-10
- source: US12823948B2
- example: Embodiment 10, in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.57
- f_number: 2.25
- half_field_deg: 12.02
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 6 elements and 12 aspheric surfaces. The focal length is 16.57 mm at f/2.25.34, with a half field
of 12.02 degrees.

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
- Half field: 12.02 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 9.186 | 1.3 | 1.536 / 55.7 | element 1, asphere |
| 3 | 14.092 | 1.15 | air | asphere |
| 4 | infinity | 3.2 | 1.931 / 20.9 |  |
| 5 | infinity | 3.2 | 1.931 / 20.9 |  |
| 6 | infinity | 3.3 | air |  |
| 7 | 4.105 | 1.959 | 1.536 / 55.7 | element 2, asphere |
| 8 | -11.231 | 0.101 | air | asphere |
| 9 | -11.368 | 0.95 | 1.619 / 25.9 | element 3, asphere |
| 10 | 4.088 | 1.535 | air | asphere |
| 11 | -47.723 | 0.4 | 1.546 / 56.3 | element 4, asphere |
| 12 | -28.349 | 0.107 | air | asphere |
| 13 | -18.19 | 1.07 | 1.667 / 20.4 | element 5, asphere |
| 14 | -4.121 | 0.74 | air | asphere |
| 15 | -37.392 | 0.66 | 1.644 / 23.5 | element 6, asphere |
| 16 | 6.837 | 4.233 | air | asphere |
| 17 | infinity | 0.21 | 1.518 / 64.2 |  |
| 18 | infinity | 1.145 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -9.02 | 2.68E-03 | -4.97E-04 | 1.25E-04 | -2.04E-05 | 2.19E-06 | -1.52E-07 | 6.7E-09 |
| 3 | 4.77 | 1.46E-03 | -6.71E-04 | 2.1E-04 | -4.07E-05 | 5.17E-06 | -4.32E-07 | 2.31E-08 |
| 7 | 0.801 | -8.52E-04 | 4.53E-04 | -6.78E-04 | 3.86E-04 | -1.3E-04 | 2.67E-05 | -3.31E-06 |
| 8 | -0.0446 | 6.19E-03 | -1.42E-03 | 3E-04 | -8E-05 | 2.25E-05 | -4.82E-06 | 6.57E-07 |
| 9 | 3.49 | -3.54E-04 | 1.95E-04 | 2.31E-05 | -2.31E-06 | 0 | 0 | 0 |
| 10 | -0.943 | -4.7E-03 | 1.78E-03 | -6.48E-04 | 8.27E-04 | -5.45E-04 | 2E-04 | -4.18E-05 |
| 11 | -99 | -3.13E-03 | 1.26E-05 | 1.97E-04 | -5.08E-05 | -3.82E-06 | 5.34E-07 | 6.98E-09 |
| 12 | 81.7 | 4.21E-03 | -7.47E-05 | -1.56E-04 | -1.44E-05 | 1.14E-06 | 2E-07 | -1.81E-08 |
| 13 | -68.8 | 5.8E-03 | 1.85E-03 | -1.86E-03 | 4.92E-04 | -6.48E-05 | 4.86E-06 | -2.13E-07 |
| 14 | -1.87 | 6.37E-03 | 2.41E-03 | -3.26E-03 | 1.31E-03 | -3.02E-04 | 4.34E-05 | -3.76E-06 |
| 15 | -1.53e-05 | -6.31E-03 | -8.32E-04 | 3.33E-03 | -6.61E-03 | 5.19E-03 | -1.93E-03 | 1.11E-04 |
| 16 | -1.47 | -1.57E-02 | 1.44E-03 | 5.02E-04 | -1.41E-03 | 9.74E-04 | -2.71E-04 | -1.95E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -1.7E-10 | 1.9E-12 |
| 3 | -7.16E-10 | 9.78E-12 |
| 7 | 2.28E-07 | -6.75E-09 |
| 8 | -5.02E-08 | 1.6E-09 |
| 10 | 4.63E-06 | -2.11E-07 |
| 11 | 1.09E-09 | 2.67E-13 |
| 12 | 2.06E-11 | -5.4E-11 |
| 13 | 5.14E-09 | -5.29E-11 |
| 14 | 1.77E-07 | -3.47E-09 |
| 15 | 2.24E-04 | -1.14E-04 |
| 16 | 4.09E-05 | -1.51E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.57 | mm | 0.0663 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints A10 of surface 9 as -2.31E-03. The sister embodiments have about -2.3E-06, and
  with -2.31E-06 the lens is sharp on the axis, so this is used.
