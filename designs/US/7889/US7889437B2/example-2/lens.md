# Zoom lens, 13 elements, 1 to 13.73 mm, f/2.87 to 5.5

- lens: US7889437B2/example-2
- source: US7889437B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 13.73
- f_number: 2.87 to 5.5
- half_field_deg: 37.65 to 3.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
zoom lens". It has 13 elements and one aspheric surface. The focal length is 1 to 13.73 mm at f/2.87
to 5.5, with a half field of 37.65 to 3.2 degrees. The table gives 3 positions.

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
| 1 | 1 | 2.87 | 37.65 | 0.17 | 3.95 | 1.48 | 1.05 | 1.45 | 0.354312 |
| 2 | 7.96 | 3.84 | 5.4 | 5.65 | 0.47 | 0.28 | 2.1 | 2.91 | 0.350475 |
| 3 | 13.73 | 5.5 | 3.2 | 6.6 | 0.26 | 0.19 | 4.57 | 1.4 | 0.354773 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.647 | 0.33 | 1.8061 / 33.3 | element 1 |
| 2 | 5.864 | 1.02 | 1.496999 / 81.5 | element 2 |
| 3 | 170.503 | 0.03 | air |  |
| 4 | 6.267 | 0.76 | 1.696797 / 55.5 | element 3 |
| 5 | 32.141 | d5 | air |  |
| 6 | 9.863 | 0.18 | 1.882997 / 40.8 | element 4 |
| 7 | 1.793 | 0.46 | air |  |
| 8 | 6.243 | 0.15 | 1.882997 / 40.8 | element 5 |
| 9 | 1.862 | 0.58 | air |  |
| 10 | -4.514 | 0.14 | 1.8061 / 33.3 | element 6 |
| 11 | 50.598 | 0.02 | air |  |
| 12 | 3.975 | 0.29 | 1.92286 / 18.9 | element 7 |
| 13 | -13.67 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 1.868 | 0.62 | 1.583126 / 59.4 | element 8, asphere |
| 16 | 32.615 | 0.41 | air |  |
| 17 | 5.511 | 0.21 | 1.582673 / 46.4 | element 9 |
| 18 | 2.135 | 0.04 | air |  |
| 19 | 3.024 | 0.14 | 2.0033 / 28.3 | element 10 |
| 20 | 1.265 | 0.39 | 1.696797 / 55.5 | element 11 |
| 21 | -9.816 | d21 | air |  |
| 22 | 4.511 | 0.41 | 1.754998 / 52.3 | element 12 |
| 23 | -4.113 | 0.1 | 1.834 / 37.2 | element 13 |
| 24 | 27.588 | d24 | air |  |
| 25 | infinity | 0.14 | 1.51633 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.0627526 | -1.31808E-02 | 1.82424E-03 | -8.73109E-03 | 6.9011E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 7.96 | mm | 0.0796 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 13.73 | mm | 0.0549 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the patent prints 12.6 degrees at position 2. This does not fit the printed image height
  (0.75) and focal length, which give the 5.4 degrees used here.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
