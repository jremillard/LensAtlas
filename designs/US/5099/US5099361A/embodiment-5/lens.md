# Projection lens, 11 elements, 50 mm, f/2.8

- lens: US5099361A/embodiment-5
- source: US5099361A
- example: Embodiment 5, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50
- f_number: 2.8
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens and
projection television system using the same". It has 11 elements with spherical surfaces only. The
focal length is 50 mm at f/2.8, with a half field of 34 degrees.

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
- Half field: 34.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 139.093 | 8.4 | 1.51825 / 63.8 | element 1, conic |
| 2 | 1883.809 | 5.18 | air |  |
| 3 | 44.322 | 6 | 1.51825 / 63.8 | element 2 |
| 4 | 26.61 | 11.06 | air |  |
| 5 | 1031.968 | 2.21 | 1.52555 / 50.5 | element 3 |
| 6 | 28.804 | 18.76 | air |  |
| 7 | 74.902 | 17.33 | 1.85503 / 23.7 | element 4 |
| 8 | -372.104 | 6.68 | air |  |
| 9 | 271.686 | 17.77 | 1.79013 / 43.9 | element 5 |
| 10 | -25.786 | 2 | 1.76169 / 27.3 | element 6 |
| 11 | 74.081 | 4.62 | air |  |
| 12 | -81.511 | 4.5 | 1.77622 / 49.4 | element 7 |
| 13 | -43.199 | 1.49 | air |  |
| 14 | 204.097 | 4.11 | 1.79196 / 47.1 | element 8 |
| 15 | -122.218 | 33.6 | air |  |
| 16 | -48.652 | 2.66 | 1.62059 / 36.4 | element 9 |
| 17 | 293.965 | 6.11 | air | conic |
| 18 | -406.452 | 10.7 | 1.68083 / 55.1 | element 10, conic |
| 19 | -56.325 | 0.25 | air |  |
| 20 | 243.391 | 11.05 | 1.77622 / 49.4 | element 11 |
| 21 | -112.964 | 6.7 | air |  |
| 22 | infinity | 43.3 | 1.51825 / 63.8 |  |
| 23 | infinity | -2.681066 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | 0.3664325 |
| 17 | 12.2907 |
| 18 | 21.18076 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
