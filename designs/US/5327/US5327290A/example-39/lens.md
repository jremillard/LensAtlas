# Zoom lens, 4 elements, 29 to 53.3 mm, f/4.1 to 7.6

- lens: US5327290A/example-39
- source: US5327290A
- example: Example 39, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 53.3
- f_number: 4.1 to 7.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact size zoom lens system". It
has 4 elements and 4 aspheric surfaces. The focal length is 29 to 53.3 mm at f/4.1 to 7.6. The table
gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 29 | 4.1 | not given | 13.287 | 6.233265 |
| 2 | 39.3 | 5.6 | not given | 8.172 | 17.526125 |
| 3 | 53.3 | 7.6 | not given | 4.4 | 32.844552 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.152 | 3.2 | 1.5834 / 30.23 | element 1, asphere |
| 2 | -128.929 | 1.5 | air | asphere |
| 3 | 47.394 | 8.556 | 1.51728 / 69.68 | element 2 |
| 4 | -11.107 | d4 | air |  |
| 5 | -19.81 | 3 | 1.5834 / 30.23 | element 3, asphere |
| 6 | -14.782 | 5.5 | air |  |
| 7 | -10.603 | 1.044 | 1.8075 / 35.43 | element 4, asphere |
| 8 | -36.267 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 1.3111 | 1.12E-04 | 8.4687E-07 | -1.2491E-08 |
| 2 | 0.1805 | 2.7319E-04 | 2.8523E-06 | 1.2017E-08 |
| 5 | -0.36333 | 2.4033E-05 | 1.1763E-07 | 1.0013E-09 |
| 7 | -0.15039 | -4.0555E-06 | -1.9877E-07 | 8.1245E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Example 39 in text.md |
| f_2 | focal length | position 2 | 39.3 | mm | 0.157 | printed | lens table of Example 39 in text.md |
| f_3 | focal length | position 3 | 53.3 | mm | 0.213 | printed | lens table of Example 39 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
