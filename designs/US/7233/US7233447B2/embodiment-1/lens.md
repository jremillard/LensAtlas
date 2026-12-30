# Zoom projection lens, 13 elements, 1 to 1.8 mm, f/1.7 to 2

- lens: US7233447B2/embodiment-1
- source: US7233447B2
- example: Embodiment 1, in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.8
- f_number: 1.7 to 2
- half_field_deg: 32 to 18.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Fujinon Corporation from the patent "Zoom lens and projection display
device which uses same". It has 13 elements and 2 aspheric surfaces. The focal length is 1 to 1.8 mm
at f/1.7 to 2, with a half field of 32 to 18.6 degrees. The table gives 2 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d13 | d15 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.7 | 32 | 1.234 | 0.572 | 0.523 | 0.068 | 0.01 | -0.028895 |
| 2 | 1.8 | 2 | 18.6 | 0.264 | 0.245 | 0.1 | 0.923 | 0.874 | -0.02881 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.073 | 0.177 | 1.713 / 53.9 | element 1 |
| 2 | 1.421 | 0.316 | air |  |
| 3 | 2.089 | 0.101 | 1.53039 / 55.2 | element 2, asphere |
| 4 | 1.275 | 0.766 | air | asphere |
| 5 | -3.322 | 0.078 | 1.497 / 81.6 | element 3 |
| 6 | 3.322 | d6 | air |  |
| 7 | 5.592 | 0.239 | 1.834 / 37.2 | element 4 |
| 8 | -5.592 | 0.01 | air |  |
| 9 | 3.111 | 0.253 | 1.801 / 35 | element 5 |
| 10 | 10.075 | d10 | air |  |
| 11 | -4.674 | 0.186 | 1.58913 / 61.2 | element 6 |
| 12 | -2.372 | 0.071 | 1.84666 / 23.8 | element 7 |
| 13 | -6.824 | d13 | air |  |
| 14 | 3.156 | 0.253 | 1.7725 / 49.6 | element 8 |
| 15 | -5.74 | d15 | air |  |
| 16 | 1.876 | 0.101 | 1.6398 / 34.5 | element 9 |
| 17 | 1.082 | 0.459 | air |  |
| 18 | -0.911 | 0.066 | 1.80518 / 25.4 | element 10 |
| 19 | 3.098 | 0.381 | 1.497 / 81.6 | element 11 |
| 20 | -1.3 | 0.01 | air |  |
| 21 | 11.046 | 0.351 | 1.762 / 40.1 | element 12 |
| 22 | -1.811 | d22 | air |  |
| 23 | 3.578 | 0.303 | 1.834 / 37.2 | element 13 |
| 24 | -14.723 | 0.626 | air |  |
| 25 | infinity | 1.382 | 1.51633 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.651 | -1.581E-02 | 1.157E-02 | 3.191E-03 | 7.834E-04 |
| 4 | -0.091 | -4.116E-02 | 2.111E-03 | 4.449E-03 | -1.313E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 1.8 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The text says that the stop is between the third and the fourth lens group. The table does not give
  its place.
