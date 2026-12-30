# Zoom lens, 8 elements, 5.81 to 11.62 mm, f/2.58 to 5

- lens: US7248418B2/example-6
- source: US7248418B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.81 to 11.62
- f_number: 2.58 to 5
- half_field_deg: 27.3 to 14.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 8 elements and 4 aspheric surfaces. The focal length is 5.81 to 11.62 mm
at f/2.58 to 5, with a half field of 27.3 to 14.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 5.81 | 2.58 | 27.3 | 6.18 | 2.93 | 0.5 | 0.606468 |
| 2 | 8.13 | not given | not given | 4.45 | 1.53 | 3.64 | 0.592079 |
| 3 | 11.62 | 5 | 14.45 | 0.98 | 0.49 | 8.14 | 0.603715 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.228 | 0.8 | 1.696797 / 55.5 | element 1 |
| 2 | 6.56 | 2.5 | air |  |
| 3 | infinity | 7.5 | 1.696797 / 55.5 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 17.09 | 1.7 | 1.719995 / 50.2 | element 2 |
| 6 | -184.75 | d6 | air |  |
| 7 | infinity | 0.7 | air | stop |
| 8 | 8.734 | 1.7 | 1.733997 / 51.5 | element 3 |
| 9 | 20.421 | 0.4 | air |  |
| 10 | 34.53 | 1.7 | 1.719995 / 50.2 | element 4 |
| 11 | -8.541 | 0.6 | 1.800999 / 35 | element 5 |
| 12 | 12.151 | 0.2 | air |  |
| 13 | 7.827 | 1.7 | 1.48749 / 70.2 | element 6, asphere |
| 14 | -4.744 | d14 | air | asphere |
| 15 | 926.758 | 1.5 | 1.749497 / 35.3 | element 7, asphere |
| 16 | -1871.398 | 0.5 | air | asphere |
| 17 | -7.786 | 0.7 | 1.729157 / 54.7 | element 8 |
| 18 | 12.012 | d18 | air |  |
| 19 | infinity | 0.6 | 1.51633 / 64.1 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -14.6645 | -6.87569E-04 | -6.8844E-04 | -3.5149E-05 | -1.21669E-05 |
| 14 | 0.703414 | 1.176E-04 | -4.53702E-04 | 1.23625E-05 | -8.60067E-06 |
| 15 | -4707610 | 4.09016E-03 | -4.72506E-04 | 1.62987E-04 | -1.49799E-05 |
| 16 | -3933610 | 4.73146E-03 | -5.89916E-05 | 1.00802E-04 | -2.00945E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.81 | mm | 0.0232 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 8.13 | mm | 0.0325 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 11.62 | mm | 0.0465 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
