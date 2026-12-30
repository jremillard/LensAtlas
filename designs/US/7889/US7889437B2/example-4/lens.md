# Zoom lens, 13 elements, 1 to 17 mm, f/2.87 to 5.74

- lens: US7889437B2/example-4
- source: US7889437B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 17
- f_number: 2.87 to 5.74
- half_field_deg: 37.7 to 2.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
zoom lens". It has 13 elements and one aspheric surface. The focal length is 1 to 17 mm at f/2.87 to
5.74, with a half field of 37.7 to 2.55 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d21 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.87 | 37.7 | 0.17 | 3.93 | 1.42 | 1.14 | 1.44 | 0.344619 |
| 2 | 8.40 | 3.68 | 5.4 | 5.66 | 0.42 | 0.23 | 2.16 | 2.93 | 0.340881 |
| 3 | 17 | 5.74 | 2.55 | 6.57 | 0.28 | 0.23 | 5.96 | 0.54 | 0.322461 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.891 | 0.33 | 1.8061 / 33.3 | element 1 |
| 2 | 5.854 | 1.03 | 1.496999 / 81.5 | element 2 |
| 3 | 232.443 | 0.03 | air |  |
| 4 | 6.68 | 0.76 | 1.729157 / 54.7 | element 3 |
| 5 | 49.49 | d5 | air |  |
| 6 | 12.5 | 0.18 | 1.882997 / 40.8 | element 4 |
| 7 | 1.81 | 0.44 | air |  |
| 8 | 5.862 | 0.15 | 1.882997 / 40.8 | element 5 |
| 9 | 1.872 | 0.59 | air |  |
| 10 | -4.349 | 0.14 | 1.8061 / 33.3 | element 6 |
| 11 | 51.393 | 0.02 | air |  |
| 12 | 4.005 | 0.33 | 1.92286 / 18.9 | element 7 |
| 13 | -13.683 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 1.874 | 0.62 | 1.583126 / 59.4 | element 8, asphere |
| 16 | 144.162 | 0.52 | air |  |
| 17 | 9.133 | 0.21 | 1.595509 / 39.2 | element 9 |
| 18 | 2.049 | 0.04 | air |  |
| 19 | 3.024 | 0.14 | 2.0033 / 28.3 | element 10 |
| 20 | 1.319 | 0.39 | 1.712995 / 53.9 | element 11 |
| 21 | -9.408 | d21 | air |  |
| 22 | 3.978 | 0.41 | 1.772499 / 49.6 | element 12 |
| 23 | -4.003 | 0.1 | 1.834 / 37.2 | element 13 |
| 24 | 25.603 | d24 | air |  |
| 25 | infinity | 0.14 | 1.51633 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.128224 | -1.20097E-02 | 2.31091E-03 | -8.60297E-03 | 5.31285E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 8.40 | mm | 0.084 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 17 | mm | 0.068 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the patent prints 12.4 degrees at position 2. This does not fit the printed image height
  (0.75) and focal length, which give the 5.4 degrees used here.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
