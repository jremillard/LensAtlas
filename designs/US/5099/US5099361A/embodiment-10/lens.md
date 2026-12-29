# Projection lens, 11 elements, 50.04 mm, f/2.8

- lens: US5099361A/embodiment-10
- source: US5099361A
- example: Embodiment 10, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50.04
- f_number: 2.8
- half_field_deg: 34.2
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens and
projection television system using the same". It has 11 elements with spherical surfaces only. The
focal length is 50.04 mm at f/2.8, with a half field of 34.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.457 | 8.4 | 1.51825 / 63.8 | element 1, conic |
| 2 | 483.92 | 5.18 | air |  |
| 3 | 48.101 | 6 | 1.51825 / 63.8 | element 2 |
| 4 | 28.146 | 9.91 | air |  |
| 5 | 575.308 | 2.21 | 1.52555 / 50.5 | element 3 |
| 6 | 28.386 | 18.76 | air |  |
| 7 | 74.902 | 17.33 | 1.85503 / 23.7 | element 4 |
| 8 | -372.104 | 6.68 | air |  |
| 9 | 271.686 | 17.77 | 1.79013 / 43.9 | element 5 |
| 10 | -25.786 | 2 | 1.76169 / 27.3 | element 6 |
| 11 | 74.081 | 4.62 | air |  |
| 12 | -81.511 | 4.5 | 1.77622 / 49.4 | element 7 |
| 13 | -43.199 | 1.49 | air |  |
| 14 | 204.097 | 4.11 | 1.79196 / 47.1 | element 8 |
| 15 | -122.218 | 33.6 | air |  |
| 16 | -46.081 | 2.66 | 1.62059 / 36.4 | element 9 |
| 17 | 228.576 | 6.11 | air |  |
| 18 | -509.475 | 10.7 | 1.68083 / 55.1 | element 10 |
| 19 | -54.905 | 0.25 | air |  |
| 20 | 238.75 | 11.05 | 1.77622 / 49.4 | element 11, conic |
| 21 | -103.16 | 6.7 | air |  |
| 22 | infinity | 43.3 | 1.51825 / 63.8 |  |
| 23 | infinity | -2.676523 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -0.2929722 |
| 20 | -19.5046 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50.04 | mm | 0.2 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
