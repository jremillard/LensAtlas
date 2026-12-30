# Zoom lens, 15 elements, 1 to 5.95 mm, f/1.4

- lens: US4653874A/example-2
- source: US4653874A
- example: Example 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.95
- f_number: 1.4
- half_field_deg: 25.55 to 4.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements and one
aspheric surface. The focal length is 1 to 5.95 mm at f/1.4, with a half field of 25.55 to 4.6
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.4 | 25.55 | 0.098 | 2.863 | 0.296 | 0.195046 |
| 2 | 2.85 | 1.4 | not given | 1.967 | 0.726 | 0.564 | 0.196096 |
| 3 | 5.95 | 1.4 | 4.6 | 2.765 | 0.242 | 0.249 | 0.1977 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.687 | 0.74 | 1.6968 / 55.5 | element 1 |
| 2 | -10.65 | 0.09 | air |  |
| 3 | -9.538 | 0.17 | 1.58349 / 29.8 | element 2 |
| 4 | 5.224 | 0.01 | air |  |
| 5 | 3.07 | 0.91 | 1.49171 / 57.4 | element 3, asphere |
| 6 | -12.312 | d6 | air |  |
| 7 | 5.82 | 0.1 | 1.7725 / 49.6 | element 4 |
| 8 | 1.439 | 0.45 | air |  |
| 9 | -1.716 | 0.09 | 1.6968 / 55.5 | element 5 |
| 10 | 2.132 | 0.27 | 1.84666 / 23.9 | element 6 |
| 11 | -25.15 | d11 | air |  |
| 12 | -2.187 | 0.09 | 1.6968 / 55.5 | element 7 |
| 13 | -15.366 | d13 | air |  |
| 14 | infinity | 0.09 | air | stop |
| 15 | 9.432 | 0.44 | 1.63854 / 55.4 | element 8 |
| 16 | -1.97 | 0.09 | air |  |
| 17 | 2.777 | 0.35 | 1.60311 / 60.7 | element 9 |
| 18 | -8.218 | 0.18 | air |  |
| 19 | -2.171 | 0.11 | 1.7552 / 27.5 | element 10 |
| 20 | 15.171 | 0.01 | air |  |
| 21 | 1.86 | 0.43 | 1.60311 / 60.7 | element 11 |
| 22 | -47.885 | 1.47 | air |  |
| 23 | -28.974 | 0.13 | 1.51633 / 64.1 | element 12 |
| 24 | -3.661 | 0.01 | air |  |
| 25 | 1.731 | 0.24 | 1.60311 / 60.7 | element 13 |
| 26 | 17.427 | 0.17 | air |  |
| 27 | -1.219 | 0.09 | 1.80518 / 25.4 | element 14 |
| 28 | -2.446 | 0.17 | air |  |
| 29 | infinity | 0.52 | 1.51633 / 64.1 | element 15 |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -2.953E-03 | -3.669E-04 | -1.963E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 2.85 | mm | 0.0114 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 5.95 | mm | 0.0238 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent calls the variable space behind surface 13 D14 in its table of spaces, and prints
  "Stop" for the radii of the plane glass block, surfaces 29 and 30.
