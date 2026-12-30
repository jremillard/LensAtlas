# Zoom lens, 13 elements, 1 to 13.72 mm, f/2.87 to 5.53

- lens: US7889437B2/example-3
- source: US7889437B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: constant index
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 13.72
- f_number: 2.87 to 5.53
- half_field_deg: 37.65 to 3.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
zoom lens". It has 13 elements and one aspheric surface. The focal length is 1 to 13.72 mm at f/2.87
to 5.53, with a half field of 37.65 to 3.2 degrees. The table gives 3 positions.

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
| 1 | 1 | 2.87 | 37.65 | 0.17 | 3.84 | 1.52 | 1.04 | 1.5 | 0.313512 |
| 2 | 8.00 | 3.85 | 5.4 | 5.59 | 0.44 | 0.29 | 2.04 | 3 | 0.300316 |
| 3 | 13.72 | 5.53 | 3.2 | 6.53 | 0.26 | 0.19 | 4.58 | 1.41 | 0.297401 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.538 | 0.33 | 1.8061 / 33.3 | element 1 |
| 2 | 5.876 | 1.02 | 1.496999 / 81.5 | element 2 |
| 3 | 174.059 | 0.03 | air |  |
| 4 | 6.224 | 0.77 | 1.696797 / 55.5 | element 3 |
| 5 | 31.54 | d5 | air |  |
| 6 | 9.879 | 0.18 | 1.882997 / 40.8 | element 4 |
| 7 | 1.787 | 0.46 | air |  |
| 8 | 6.216 | 0.15 | 1.882997 / 40.8 | element 5 |
| 9 | 1.861 | 0.59 | air |  |
| 10 | -4.409 | 0.14 | 1.8061 / 33.3 | element 6 |
| 11 | 61.564 | 0.02 | air |  |
| 12 | 4.113 | 0.37 | 1.92286 / 18.9 | element 7 |
| 13 | -13.257 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 1.837 | 0.62 | 1.583126 / 59.4 | element 8, asphere |
| 16 | 60.337 | 0.44 | air |  |
| 17 | 8.527 | 0.21 | 1.595509 / 39.2 | element 9 |
| 18 | 1.974 | 0.05 | air |  |
| 19 | 3.006 | 0.14 | 2.0033 / 28.3 | element 10 |
| 20 | 1.37 | 0.39 | 1.712995 / 53.9 | element 11 |
| 21 | -7.728 | d21 | air |  |
| 22 | 4.418 | 0.41 | 1.754998 / 52.3 | element 12 |
| 23 | -3.797 | 0.1 | 1.834 / 37.2 | element 13 |
| 24 | 22.664 | d24 | air |  |
| 25 | infinity | 0.14 | 1.51633 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

| surface | K | A4 | A5 | A6 | A7 |
|---|---|---|---|---|---|
| 15 | -0.0582469 | -1.3891E-02 | 7.57297E-04 | -8.91734E-03 | 6.88889E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 8.00 | mm | 0.08 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 13.72 | mm | 0.0549 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the patent prints 12.6 degrees at position 2. This does not fit the printed image height
  (0.75) and focal length, which give the 5.4 degrees used here.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
