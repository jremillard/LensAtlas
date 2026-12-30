# Zoom lens, 7 elements, 5.5 to 17.28 mm, f/2.9 to 5.24

- lens: US7289275B2/example-1
- source: US7289275B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.5 to 17.28
- f_number: 2.9 to 5.24
- half_field_deg: 29.7 to 10
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having the system". It has 7 elements and one aspheric surface. The focal length is 5.5 to 17.28 mm
at f/2.9 to 5.24, with a half field of 29.7 to 10 degrees. The table gives 3 positions.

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
| 1 | 5.5 | 2.9 | 29.7 | 19.11 | 4.06 | 4.71 | 0.496925 |
| 2 | not given | not given | not given | 3.2 | 13.91 | 4.36 | 2.977235 |
| 3 | 17.28 | 5.24 | 10 | 3.22 | 19.62 | 3.92 | 0.494323 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.729 | 1.5 | 1.68343 / 52.4 | element 1 |
| 2 | 4.941 | 2.8 | air | asphere |
| 3 | 8.81 | 1.7 | 1.84666 / 23.9 | element 2 |
| 4 | 14.324 | d4 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | 14.614 | 1.75 | 1.696797 / 55.5 | element 3 |
| 7 | -47.546 | 0.1 | air |  |
| 8 | 6.508 | 2.35 | 1.603112 / 60.6 | element 4 |
| 9 | -14.435 | 1.85 | 1.8061 / 33.3 | element 5 |
| 10 | 5.344 | 1.36 | air |  |
| 11 | 44.265 | 1.5 | 1.772499 / 49.6 | element 6 |
| 12 | -20.712 | d12 | air |  |
| 13 | 17.6 | 1.5 | 1.48749 / 70.2 | element 7 |
| 14 | -37.974 | d14 | air |  |
| 15 | infinity | 0.81 | 1.51633 / 64.1 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.57051 | 1.0004E-03 | 2.52797E-06 | -2.11744E-07 | 5.48035E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.5 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 17.28 | mm | 0.0691 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
- The patent prints "2w = 29.7 to 10.0" for this example. These must be the half fields: with them
  the image height is about 3 mm as in examples 11 to 14, where the printed 2w is the full field.
- The patent prints 12.95 mm for position 2. The printed spaces give 14.7 mm and an image 2.5 mm
  further back than at the other positions. With d4 = 5.6 instead of the printed 3.20 both would
  fit, so that space is probably a misprint. It stays as printed.
