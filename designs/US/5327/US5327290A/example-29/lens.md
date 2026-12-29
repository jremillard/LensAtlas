# Zoom lens, 4 elements, 29 to 53.3 mm, f/3.6 to 6.7

- lens: US5327290A/example-29
- source: US5327290A
- example: Example 29, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 53.3
- f_number: 3.6 to 6.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact size zoom lens system". It
has 4 elements and 3 aspheric surfaces. The focal length is 29 to 53.3 mm at f/3.6 to 6.7. The table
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
| 1 | 29 | 3.6 | not given | 12.172 | 6.563905 |
| 2 | 39.3 | 5 | not given | 7.814 | 17.054877 |
| 3 | 53.3 | 6.7 | not given | 4.6 | 31.287159 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.097 | 3 | 1.84666 / 23.82 | element 1, asphere |
| 2 | -49.435 | 1.6 | air | asphere |
| 3 | 43.967 | 8 | 1.493 / 58.34 | element 2 |
| 4 | -10.415 | d4 | air |  |
| 5 | -28.782 | 3 | 1.493 / 58.34 | element 3, asphere |
| 6 | -20.781 | 5.4 | air |  |
| 7 | -10.229 | 1.1 | 1.744 / 44.93 | element 4 |
| 8 | -39.148 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -1.12243 | 8.0992E-05 | 1.5371E-06 | -1.572E-08 |
| 2 | -6.1536 | 2.21E-04 | 2.3097E-06 | 2.8762E-08 |
| 5 | -6.0602 | 3.1888E-05 | 2.1809E-07 | 4.4687E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Example 29 in text.md |
| f_2 | focal length | position 2 | 39.3 | mm | 0.157 | printed | lens table of Example 29 in text.md |
| f_3 | focal length | position 3 | 53.3 | mm | 0.213 | printed | lens table of Example 29 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
