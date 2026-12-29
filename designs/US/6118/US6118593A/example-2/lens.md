# Zoom lens, 12 elements, 1 to 31.35 mm, f/1.65 to 3.7

- lens: US6118593A/example-2
- source: US6118593A
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 31.35
- f_number: 1.65 to 3.7
- half_field_deg: 31.5 to 1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 12 elements and 2 aspheric surfaces. The focal length is 1 to 31.35 mm at f/1.65 to
3.7, with a half field of 31.5 to 1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 31.5 | 0.28 | 10.59 | 4.52 | 2.157542 |
| 2 | 11.56 | not given | not given | 8.9 | 1.97 | 2.05 | 4.629639 |
| 3 | 31.35 | 3.7 | 1 | 10.54 | 0.32 | 4.28 | 2.41036 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.935 | 0.44 | 1.84666 / 23.8 | element 1 |
| 2 | 9.291 | 1.5 | 1.622992 / 58.2 | element 2 |
| 3 | -273.258 | 0.05 | air |  |
| 4 | 9.603 | 0.82 | 1.834807 / 42.7 | element 3 |
| 5 | 26.112 | d5 | air |  |
| 6 | 4.74 | 0.2 | 1.804 / 46.6 | element 4 |
| 7 | 1.527 | 1 | air |  |
| 8 | -5.294 | 0.17 | 1.772499 / 49.6 | element 5 |
| 9 | 4.724 | 0.05 | air |  |
| 10 | 3.071 | 0.65 | 1.84666 / 23.8 | element 6 |
| 11 | -19.602 | 0.11 | air |  |
| 12 | -6.087 | 0.17 | 1.834 / 37.2 | element 7 |
| 13 | 91.367 | d13 | air |  |
| 14 | infinity | 0.35 | air | stop |
| 15 | 9.408 | 0.8 | 1.583126 / 59.4 | element 8, asphere |
| 16 | -6.767 | 0.05 | air |  |
| 17 | 8.654 | 0.62 | 1.603112 / 60.6 | element 9 |
| 18 | -9.191 | 0.16 | air |  |
| 19 | -4.58 | 0.2 | 1.834807 / 42.7 | element 10 |
| 20 | 67.415 | d20 | air |  |
| 21 | 3.92 | 0.17 | 1.805181 / 25.4 | element 11 |
| 22 | 2.284 | 0.9 | 1.583126 / 59.4 | element 12 |
| 23 | -6.947 | 1.15 | air | asphere |
| 24 | infinity | 0.87 | 1.51633 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 2.53535 | 1.02195E-03 | 1.50257E-04 | -7.45575E-06 | 2.88428E-06 |
| 23 | -6.32967 | 1.83073E-05 | -6.82268E-05 | 1.20294E-04 | -7.19961E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 11.56 | mm | 0.0462 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 31.35 | mm | 0.125 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
