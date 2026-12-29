# Zoom lens, 11 elements, 28.84 to 101.06 mm, f/4.33 to 9

- lens: US6028716A/example-11
- source: US6028716A
- example: Example 11, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 101.06
- f_number: 4.33 to 9
- half_field_deg: 36.9 to 12.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements and one
aspheric surface. The focal length is 28.84 to 101.06 mm at f/4.33 to 9, with a half field of 36.9
to 12.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d11 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.84 | 4.33 | 36.9 | 1.28 | 12.25 | 1.5 | 12.88 | 8.689379 |
| 2 | 53.99 | not given | not given | 2.1 | 7.33 | 3.84 | 5.14 | 31.141484 |
| 3 | 101.06 | 9 | 12.1 | 3.02 | 0.79 | 6.59 | 0.8 | 64.703022 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.26 | 3.3 | 1.51633 / 64.2 | element 1 |
| 2 | -73.65 | d2 | air |  |
| 3 | -43.75 | 1.2 | 1.804 / 46.6 | element 2 |
| 4 | 18.2 | 1.66 | air |  |
| 5 | 21.94 | 3 | 1.84665 / 23.8 | element 3 |
| 6 | 101.94 | d6 | air |  |
| 7 | 16.54 | 0.9 | 1.84665 / 23.8 | element 4 |
| 8 | 11.47 | 4.8 | 1.48749 / 70.2 | element 5 |
| 9 | -22.49 | 1.1 | 1.84665 / 23.8 | element 6 |
| 10 | -25.48 | 0.8 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -24.98 | 1.6 | 1.80518 / 25.4 | element 7, asphere |
| 13 | -47.12 | 1.6 | air |  |
| 14 | -35.21 | 1.9 | 1.65159 / 58.5 | element 8 |
| 15 | -88.13 | 3.5 | 1.77249 / 49.6 | element 9 |
| 16 | -15.9 | d16 | air |  |
| 17 | -28.58 | 2.1 | 1.84665 / 23.8 | element 10 |
| 18 | -19.52 | 3.33 | air |  |
| 19 | -17.07 | 1.8 | 1.804 / 46.6 | element 11 |
| 20 | 93.48 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 4.465 | -2.734E-05 | -1.812E-07 | 2.051E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 53.99 | mm | 0.216 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 101.06 | mm | 0.404 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
