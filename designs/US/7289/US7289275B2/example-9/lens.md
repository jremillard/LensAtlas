# Zoom lens, 7 elements, 5.6 to 21 mm, f/3.01 to 6

- lens: US7289275B2/example-9
- source: US7289275B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.6 to 21
- f_number: 3.01 to 6
- half_field_deg: 29.4 to 8.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having the system". It has 7 elements with spherical surfaces only. The focal length is 5.6 to 21 mm
at f/3.01 to 6, with a half field of 29.4 to 8.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.6 | 3.01 | 29.4 | 21.24 | 3.87 | 4.76 | 0.501504 |
| 2 | 17.44 | not given | not given | 3.41 | 18.96 | 3.87 | 0.502309 |
| 3 | 21 | 6 | 8.2 | 1.98 | 23.22 | 3.62 | 0.491799 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.307 | 1.7 | 1.6935 / 53.2 | element 1 |
| 2 | 5.346 | 3.04 | air |  |
| 3 | 8.995 | 1.85 | 1.84666 / 23.9 | element 2 |
| 4 | 13.65 | d4 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | 14.756 | 2.15 | 1.712995 / 53.9 | element 3 |
| 7 | -57.854 | 0.1 | air |  |
| 8 | 6.551 | 2.45 | 1.603112 / 60.6 | element 4 |
| 9 | -15.543 | 1.65 | 1.8061 / 33.3 | element 5 |
| 10 | 5.411 | 1.62 | air |  |
| 11 | 44.972 | 1.6 | 1.772499 / 49.6 | element 6 |
| 12 | -22.392 | d12 | air |  |
| 13 | 19.832 | 1.6 | 1.517417 / 52.4 | element 7 |
| 14 | -35.146 | d14 | air |  |
| 15 | infinity | 0.81 | 1.51633 / 64.1 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.6 | mm | 0.051 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 17.44 | mm | 0.0698 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 21 | mm | 0.084 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints "2w = 29.4 to 8.2" for this example. These must be the half fields: with them
  the image height is about 3 mm as in examples 11 to 14, where the printed 2w is the full field.
