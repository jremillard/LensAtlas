# Zoom lens, 7 elements, 5.2 to 19.4 mm, f/3.38 to 3.98

- lens: US7289275B2/example-2
- source: US7289275B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.2 to 19.4
- f_number: 3.38 to 3.98
- half_field_deg: 29.7 to 8.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having the system". It has 7 elements and one aspheric surface. The focal length is 5.2 to 19.4 mm
at f/3.38 to 3.98, with a half field of 29.7 to 8.5 degrees. The table gives 3 positions.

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
| 1 | 5.2 | 3.38 | 29.7 | 16.8 | 3.12 | 4.56 | 0.751009 |
| 2 | 15.95 | not given | not given | 2.94 | 17.24 | 3.28 | 0.721862 |
| 3 | 19.4 | 3.98 | 8.5 | 1.8 | 21.45 | 2.69 | 0.719375 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.517 | 1.2 | 1.68343 / 52.4 | element 1 |
| 2 | 4.534 | 2.7 | air | asphere |
| 3 | 7.97 | 2 | 1.84666 / 23.9 | element 2 |
| 4 | 12.658 | d4 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | 7.558 | 1.95 | 1.48749 / 70.2 | element 3 |
| 7 | -34.663 | 0.28 | air |  |
| 8 | 6.322 | 2.05 | 1.638539 / 55.4 | element 4 |
| 9 | -7.499 | 1.5 | 1.834 / 37.2 | element 5 |
| 10 | 4.833 | 0.83 | air |  |
| 11 | 20.441 | 1.5 | 1.696797 / 55.5 | element 6 |
| 12 | -21.202 | d12 | air |  |
| 13 | 46.14 | 1.25 | 1.834807 / 42.7 | element 7 |
| 14 | -35.618 | d14 | air |  |
| 15 | infinity | 0.81 | 1.51633 / 64.1 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.77797 | 1.66314E-03 | -1.23495E-05 | 3.81177E-07 | -4.17703E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 15.95 | mm | 0.0638 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 19.4 | mm | 0.0776 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints "2w = 29.7 to 8.5" for this example. These must be the half fields: with them
  the image height is about 3 mm as in examples 11 to 14, where the printed 2w is the full field.
- The patent prints "Fno = 3.38 to 3.98". The other examples end at about f/7, and at f/3.98 the
  rays do not focus at position 3, so 3.98 is probably a misprint of 6.98.
