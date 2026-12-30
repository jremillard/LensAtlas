# Zoom lens, 7 elements, 5.56 to 21 mm, f/2.99 to 6

- lens: US7289275B2/example-6
- source: US7289275B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.56 to 21
- f_number: 2.99 to 6
- half_field_deg: 29.6 to 8.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having the system". It has 7 elements and one aspheric surface. The focal length is 5.56 to 21 mm at
f/2.99 to 6, with a half field of 29.6 to 8.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.56 | 2.99 | 29.6 | 20.31 | 3.99 | 4.94 | 0.499818 |
| 2 | 17.39 | not given | not given | 3.26 | 19.69 | 3.99 | 0.490482 |
| 3 | 21 | 6 | 8.4 | 1.9 | 24.2 | 3.63 | 0.511654 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.12 | 1.55 | 1.68343 / 52.4 | element 1 |
| 2 | 5.15 | 2.92 | air | asphere |
| 3 | 9.002 | 1.65 | 1.84666 / 23.9 | element 2 |
| 4 | 14.267 | d4 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | 24.053 | 1.7 | 1.696797 / 55.5 | element 3 |
| 7 | -29.069 | 0.1 | air |  |
| 8 | 6.765 | 3.25 | 1.603112 / 60.6 | element 4 |
| 9 | -11.281 | 1.6 | 1.8061 / 33.3 | element 5 |
| 10 | 5.998 | 1.63 | air |  |
| 11 | 189.465 | 1.25 | 1.772499 / 49.6 | element 6 |
| 12 | -15.275 | d12 | air |  |
| 13 | 19.279 | 1.5 | 1.48749 / 70.2 | element 7 |
| 14 | -35.146 | d14 | air |  |
| 15 | infinity | 0.81 | 1.51633 / 64.1 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.47717 | 8.18024E-04 | 3.91469E-06 | -1.75977E-07 | 4.03752E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.56 | mm | 0.0222 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 17.39 | mm | 0.0696 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 21 | mm | 0.084 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints "2w = 29.6 to 8.4" for this example. These must be the half fields: with them
  the image height is about 3 mm as in examples 11 to 14, where the printed 2w is the full field.
