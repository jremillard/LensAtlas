# Zoom lens, 7 elements, 4.69 to 21.6 mm, f/2.58 to 5.97

- lens: US7289275B2/example-14
- source: US7289275B2
- example: Example 14, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.69 to 21.6
- f_number: 2.58 to 5.97
- half_field_deg: 32.75 to 7.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having the system". It has 7 elements and 2 aspheric surfaces. The focal length is 4.69 to 21.6 mm
at f/2.58 to 5.97, with a half field of 32.75 to 7.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.69 | 2.58 | 32.75 | 20.79 | 5.06 | 3.58 | 0.500551 |
| 2 | 12.98 | not given | not given | 5.4 | 15.84 | 3.27 | 0.502422 |
| 3 | 21.6 | 5.97 | 7.95 | 1.96 | 26.79 | 2.8 | 0.477471 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.388 | 1.8 | 1.882997 / 40.8 | element 1 |
| 2 | 5.087 | 2.9 | air | asphere |
| 3 | 9.529 | 1.75 | 1.92286 / 18.9 | element 2 |
| 4 | 16.168 | d4 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 13.199 | 1.5 | 1.693501 / 53.2 | element 3 |
| 7 | 554.461 | 0.1 | air |  |
| 8 | 6.184 | 2.25 | 1.696797 / 55.5 | element 4, asphere |
| 9 | -18.358 | 1.6 | 1.901355 / 31.6 | element 5 |
| 10 | 5.115 | 0.81 | air |  |
| 11 | 22.733 | 1.3 | 1.719995 / 50.2 | element 6 |
| 12 | -16.955 | d12 | air |  |
| 13 | 16.884 | 1.6 | 1.48749 / 70.2 | element 7 |
| 14 | -49.68 | d14 | air |  |
| 15 | infinity | 1 | 1.51633 / 64.1 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.49618 | 8.75196E-04 | -3.59972E-07 | 1.41022E-08 | 3.46972E-10 |
| 8 | -0.433552 | 1.86343E-04 | 5.39556E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.69 | mm | 0.0188 | printed | lens table of Example 14 in text.md |
| f_2 | focal length | position 2 | 12.98 | mm | 0.0519 | printed | lens table of Example 14 in text.md |
| f_3 | focal length | position 3 | 21.6 | mm | 0.0864 | printed | lens table of Example 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
