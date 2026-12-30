# Zoom lens, 7 elements, 5.15 to 19.4 mm, f/3.14 to 6.98

- lens: US7289275B2/example-3
- source: US7289275B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 19.4
- f_number: 3.14 to 6.98
- half_field_deg: 29.2 to 8.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having the system". It has 7 elements and one aspheric surface. The focal length is 5.15 to 19.4 mm
at f/3.14 to 6.98, with a half field of 29.2 to 8.5 degrees. The table gives 3 positions.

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
| 1 | 5.15 | 3.14 | 29.2 | 17.24 | 2.69 | 5.54 | 0.748029 |
| 2 | 15.75 | not given | not given | 3.68 | 19.77 | 3.42 | 0.731448 |
| 3 | 19.4 | 6.98 | 8.5 | 2.41 | 24.64 | 2.76 | 0.729317 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.036 | 1.2 | 1.68343 / 52.4 | element 1 |
| 2 | 4.5 | 3.26 | air | asphere |
| 3 | 8.896 | 2 | 1.84666 / 23.9 | element 2 |
| 4 | 14.947 | d4 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | 9.411 | 1.85 | 1.51633 / 64.1 | element 3 |
| 7 | -41.935 | 0.28 | air |  |
| 8 | 6.373 | 2.05 | 1.603112 / 60.6 | element 4 |
| 9 | -10.716 | 2.05 | 1.834 / 37.2 | element 5 |
| 10 | 5.161 | 0.83 | air |  |
| 11 | 28.615 | 1.5 | 1.603112 / 60.6 | element 6 |
| 12 | -14.456 | d12 | air |  |
| 13 | 31.147 | 1.25 | 1.712995 / 53.9 | element 7 |
| 14 | -28.821 | d14 | air |  |
| 15 | infinity | 0.81 | 1.51633 / 64.1 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.61834 | 1.40026E-03 | -1.85711E-05 | 9.56155E-07 | -2.06096E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 15.75 | mm | 0.063 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 19.4 | mm | 0.0776 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints "2w = 29.2 to 8.5" for this example. These must be the half fields: with them
  the image height is about 3 mm as in examples 11 to 14, where the printed 2w is the full field.
