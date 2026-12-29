# Zoom lens, 4 elements, 29 to 53.3 mm, f/4.1 to 7.6

- lens: US5327290A/example-28
- source: US5327290A
- example: Example 28, in text.md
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
has 4 elements and 3 aspheric surfaces. The focal length is 29 to 53.3 mm at f/4.1 to 7.6. The table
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
| 1 | 29 | 4.1 | not given | 13.41 | 6.478684 |
| 2 | 39.3 | 5.6 | not given | 8.224 | 17.930174 |
| 3 | 53.3 | 7.6 | not given | 4.4 | 33.464349 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.925 | 3.2 | 1.5834 / 30.23 | element 1, asphere |
| 2 | -97.752 | 1.5 | air | asphere |
| 3 | 25.829 | 8.357 | 1.493 / 58.34 | element 2 |
| 4 | -11.148 | d4 | air |  |
| 5 | -25.527 | 3 | 1.5834 / 30.23 | element 3, asphere |
| 6 | -18.149 | 5.5 | air |  |
| 7 | -11.378 | 1.044 | 1.8075 / 35.43 | element 4 |
| 8 | -42.21 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 1.2038 | 2.2559E-04 | 4.7146E-07 | -1.2054E-08 |
| 2 | 0.2202 | 3.3655E-04 | 2.2956E-06 | 1.842E-08 |
| 5 | -0.3398 | 2.2371E-05 | 1.2042E-07 | 1.6891E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Example 28 in text.md |
| f_2 | focal length | position 2 | 39.3 | mm | 0.157 | printed | lens table of Example 28 in text.md |
| f_3 | focal length | position 3 | 53.3 | mm | 0.213 | printed | lens table of Example 28 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
