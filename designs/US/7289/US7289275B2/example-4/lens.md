# Zoom lens, 7 elements, 5.15 to 19.4 mm, f/3.26 to 6.98

- lens: US7289275B2/example-4
- source: US7289275B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 19.4
- f_number: 3.26 to 6.98
- half_field_deg: 29.9 to 8.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having the system". It has 7 elements and one aspheric surface. The focal length is 5.15 to 19.4 mm
at f/3.26 to 6.98, with a half field of 29.9 to 8.5 degrees. The table gives 3 positions.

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
| 1 | 5.15 | 3.26 | 29.9 | 16.42 | 3.45 | 4.11 | 0.502244 |
| 2 | 16.05 | not given | not given | 2.91 | 17.45 | 3.09 | 0.533237 |
| 3 | 19.4 | 6.98 | 8.5 | 1.8 | 21.41 | 2.8 | 0.549188 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.781 | 1.4 | 1.68343 / 52.4 | element 1 |
| 2 | 4.725 | 3.01 | air | asphere |
| 3 | 8.849 | 2 | 1.84666 / 23.9 | element 2 |
| 4 | 14.412 | d4 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | 8.077 | 2.2 | 1.48749 / 70.2 | element 3 |
| 7 | -26.024 | 0.1 | air |  |
| 8 | 6.002 | 2.4 | 1.622992 / 58.2 | element 4 |
| 9 | -7.902 | 1.5 | 1.834 / 37.2 | element 5 |
| 10 | 4.629 | 0.55 | air |  |
| 11 | 22.011 | 1.5 | 1.712995 / 53.9 | element 6 |
| 12 | -24.802 | d12 | air |  |
| 13 | 37.187 | 1.3 | 1.772499 / 49.6 | element 7 |
| 14 | -28.934 | d14 | air |  |
| 15 | infinity | 0.81 | 1.51633 / 64.1 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.7596 | 1.37386E-03 | -6.0784E-06 | -6.2327E-08 | 4.79777E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 16.05 | mm | 0.0642 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 19.4 | mm | 0.0776 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints "2w = 29.9 to 8.5" for this example. These must be the half fields: with them
  the image height is about 3 mm as in examples 11 to 14, where the printed 2w is the full field.
