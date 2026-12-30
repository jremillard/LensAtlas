# Zoom lens, 7 elements, 5.6 to 21.39 mm, f/2.8 to 6.01

- lens: US7289275B2/example-8
- source: US7289275B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.6 to 21.39
- f_number: 2.8 to 6.01
- half_field_deg: 29.4 to 8.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having the system". It has 7 elements and one aspheric surface. The focal length is 5.6 to 21.39 mm
at f/2.8 to 6.01, with a half field of 29.4 to 8.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 5.6 | 2.8 | 29.4 | 18.08 | 4.02 | 0.5026 |
| 2 | 17.92 | not given | not given | 3.56 | 21.78 | 0.477912 |
| 3 | 21.39 | 6.01 | 8.1 | 2.49 | 26.79 | 0.458956 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.335 | 1.7 | 1.6935 / 53.2 | element 1 |
| 2 | 4.974 | 3.49 | air | asphere |
| 3 | 9.269 | 1.85 | 1.84666 / 23.9 | element 2 |
| 4 | 13.65 | d4 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | 14.159 | 2.15 | 1.719995 / 50.2 | element 3 |
| 7 | -39.252 | 0.1 | air |  |
| 8 | 6.742 | 2.45 | 1.603112 / 60.6 | element 4 |
| 9 | -13.884 | 1.9 | 1.8061 / 33.3 | element 5 |
| 10 | 5.305 | 1.6 | air |  |
| 11 | 70.397 | 1.6 | 1.772499 / 49.6 | element 6 |
| 12 | -21.912 | d12 | air |  |
| 13 | 21.213 | 1.6 | 1.48749 / 70.2 | element 7 |
| 14 | -35.146 | 5 | air |  |
| 15 | infinity | 0.81 | 1.51633 / 64.1 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.7266 | 1.06844E-03 | 4.12539E-06 | -4.57521E-07 | 1.16819E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.6 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 17.92 | mm | 0.0717 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 21.39 | mm | 0.0856 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints "2w = 29.4 to 8.1" for this example. These must be the half fields: with them
  the image height is about 3 mm as in examples 11 to 14, where the printed 2w is the full field.
