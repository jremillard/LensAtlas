# Zoom lens, 6 elements, 5.93 to 11.86 mm, f/2.49 to 5

- lens: US7248418B2/example-12
- source: US7248418B2
- example: Example 12, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.93 to 11.86
- f_number: 2.49 to 5
- half_field_deg: 26.85 to 14.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 6 elements and 5 aspheric surfaces. The focal length is 5.93 to 11.86 mm
at f/2.49 to 5, with a half field of 26.85 to 14.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 5.93 | 2.49 | 26.85 | 7.12 | 2.95 | 1 | 0.600151 |
| 2 | 9.49 | not given | not given | 3.78 | 1.1 | 6.2 | 0.602955 |
| 3 | 11.86 | 5 | 14.2 | 0.88 | 0.48 | 9.71 | 0.619611 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.708 | 0.8 | 1.696797 / 55.5 | element 1 |
| 2 | 7.473 | 11 | air |  |
| 3 | 20.885 | 2 | 1.49171 / 57.4 | element 2 |
| 4 | -40.235 | d4 | air | asphere |
| 5 | infinity | 0.7 | air | stop |
| 6 | 26.74 | 1.7 | 1.49171 / 57.4 | element 3, asphere |
| 7 | -9.798 | 0.15 | air | asphere |
| 8 | 13.824 | 2.77 | 1.84666 / 23.8 | element 4 |
| 9 | 5.059 | 0.3 | air |  |
| 10 | 5.955 | 1.8 | 1.49171 / 57.4 | element 5 |
| 11 | -4.398 | d11 | air | asphere |
| 12 | -20.197 | 0.8 | 1.49171 / 57.4 | element 6 |
| 13 | 3.82 | d13 | air | asphere |
| 14 | infinity | 0.6 | 1.51633 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -777.277 | -1.20138E-03 | 1.43807E-04 | -8.13715E-06 | 1.87133E-07 |
| 6 | -23.8206 | 1.13757E-06 | -1.34884E-04 | 2.17279E-05 | 3.36371E-06 |
| 7 | -1.77778 | 9.70736E-04 | 2.10087E-06 | 4.64865E-06 | 5.30854E-06 |
| 11 | 0.302269 | 2.42257E-03 | -4.1271E-04 | -1.35887E-05 | 1.6814E-05 |
| 13 | 0.437899 | -3.66696E-03 | 4.24352E-04 | -9.46709E-05 | 5.7395E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.93 | mm | 0.0237 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 9.49 | mm | 0.038 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 11.86 | mm | 0.0474 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
