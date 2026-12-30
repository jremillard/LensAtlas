# Zoom lens, 7 elements, 6.03 to 22.94 mm, f/2.7 to 5.6

- lens: US7019911B2/example-1
- source: US7019911B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.03 to 22.94
- f_number: 2.7 to 5.6
- half_field_deg: 30.5 to 8.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having the same". It has 7 elements and 2 aspheric surfaces. The focal length is 6.03 to 22.94 mm at
f/2.7 to 5.6, with a half field of 30.5 to 8.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 6.03 | 2.7 | 30.5 | 16.5 | 5.17 | 3.95 | 0.579442 |
| 2 | 11.71 | not given | not given | 4.67 | 8.96 | 5.77 | 0.578277 |
| 3 | 22.94 | 5.6 | 8.8 | 0.69 | 24.62 | 1 | 0.583815 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.239 | 1.3 | 1.80238 / 40.2 | element 1 |
| 2 | 5.262 | 1.62 | air | asphere |
| 3 | 9.055 | 1.8 | 1.84666 / 23.9 | element 2 |
| 4 | 25.992 | d4 | air |  |
| 5 | infinity | 0.64 | air | stop |
| 6 | 4.478 | 2 | 1.80238 / 40.8 | element 3, asphere |
| 7 | -26.613 | 0.5 | 1.69895 / 30.1 | element 4 |
| 8 | 3.659 | 0.7 | air |  |
| 9 | 12.478 | 0.5 | 1.69895 / 30.1 | element 5 |
| 10 | 6.194 | 1.8 | 1.58313 / 59.4 | element 6 |
| 11 | -21.779 | d11 | air |  |
| 12 | 15.944 | 1.3 | 1.48749 / 70.2 | element 7 |
| 13 | -139.647 | d13 | air |  |
| 14 | infinity | 2 | 1.51633 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.71216 | 8.94917E-04 | -5.3807E-06 | 1.191609E-08 | 1.11975E-09 |
| 6 | -0.342673 | -5.51323E-05 | 1.21893E-06 | 3.54443E-08 | -3.54915E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.03 | mm | 0.0241 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 11.71 | mm | 0.0468 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 22.94 | mm | 0.0918 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
