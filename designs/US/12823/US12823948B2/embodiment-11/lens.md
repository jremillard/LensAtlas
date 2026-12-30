# Camera lens, 6 elements, 16.57 mm, f/2.3

- lens: US12823948B2/embodiment-11
- source: US12823948B2
- example: Embodiment 11, in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.57
- f_number: 2.3
- half_field_deg: 12.02
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 6 elements and 12 aspheric surfaces. The focal length is 16.57 mm at f/2.3.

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
| 2 | 9.196 | 1.3 | 1.536 / 55.7 | element 1, asphere |
| 3 | 14.126 | 1.15 | air | asphere |
| 4 | infinity | 3.2 | 1.931 / 20.9 |  |
| 5 | infinity | 3.2 | 1.931 / 20.9 |  |
| 6 | infinity | 3.3 | air |  |
| 7 | 4.101 | 1.926 | 1.536 / 55.7 | element 2, asphere |
| 8 | -11.592 | 0.148 | air | asphere |
| 9 | -11.579 | 0.943 | 1.619 / 25.9 | element 3, asphere |
| 10 | 4.015 | 1.526 | air | asphere |
| 11 | -60.135 | 0.4 | 1.546 / 56.3 | element 4, asphere |
| 12 | -26.286 | 0.218 | air | asphere |
| 13 | -18.743 | 1.062 | 1.667 / 20.4 | element 5, asphere |
| 14 | -4.196 | 0.67 | air | asphere |
| 15 | -42.827 | 0.653 | 1.644 / 23.5 | element 6, asphere |
| 16 | 6.806 | 4.3 | air | asphere |
| 17 | infinity | 0.21 | 1.518 / 64.2 |  |
| 18 | infinity | 1.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -9.05 | 2.39E-03 | -3.08E-04 | 6.31E-05 | -8.25E-06 | 6.6E-07 | -3E-08 | 6.45E-10 |
| 3 | 4.8 | 1.03E-03 | -3.41E-04 | 8.24E-05 | -1.09E-05 | 7.78E-07 | -2.2E-08 | -4.77E-10 |
| 7 | 0.819 | -9.18E-04 | 5.48E-04 | -7.7E-04 | 4.37E-04 | -1.47E-04 | 3.02E-05 | -3.75E-06 |
| 8 | -0.851 | 6.59E-03 | -1.57E-03 | 3.5E-04 | -1.01E-04 | 3.05E-05 | -6.65E-06 | 9E-07 |
| 9 | 3.05 | -3.07E-04 | 2.03E-04 | 2.36E-05 | -2.29E-06 | 0 | 0 | 0 |
| 10 | -0.981 | -5.16E-03 | 1.09E-03 | 4.78E-04 | 7.95E-05 | -2.53E-04 | 1.31E-04 | -3.24E-05 |
| 11 | -95.5 | -3.61E-03 | -3.15E-05 | 1.95E-04 | -5.14E-05 | -3.97E-06 | 4.98E-07 | 3.67E-10 |
| 12 | 87.4 | 4.28E-03 | -9.12E-05 | -1.61E-04 | -1.53E-05 | 1.04E-06 | 1.89E-07 | -1.86E-08 |
| 13 | -73.8 | 5.98E-03 | 1.12E-03 | -1.24E-03 | 2.98E-04 | -3.38E-05 | 2.1E-06 | -7.26E-08 |
| 14 | -1.86 | 6.59E-03 | 1.69E-03 | -2.73E-03 | 1.16E-03 | -2.82E-04 | 4.23E-05 | -3.79E-06 |
| 15 | -0.000000000000972 | -4.61E-03 | -3.82E-03 | 5.5E-03 | -9.18E-03 | 9.05E-03 | -5.62E-03 | 2.33E-03 |
| 16 | -1.49 | -1.37E-02 | -1.19E-03 | 4.99E-04 | 1.21E-03 | -1.92E-03 | 1.46E-03 | -6.96E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -1.37E-12 | -1.16E-13 |
| 3 | 4.32E-11 | -6.86E-13 |
| 7 | 2.58E-07 | -7.64E-09 |
| 8 | -6.78E-08 | 2.13E-09 |
| 10 | 3.99E-06 | -1.96E-07 |
| 11 | 1.92E-10 | -2.47E-17 |
| 12 | 5.58E-11 | -4.45E-11 |
| 13 | 1.3E-09 | -9.42E-12 |
| 14 | 1.83E-07 | -3.66E-09 |
| 15 | -6.62E-04 | 1.3E-04 |
| 16 | 2.25E-04 | -5.04E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.57 | mm | 0.0663 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints K of surface 8 as "-8.51E-011". It is read as -8.51E-01.
