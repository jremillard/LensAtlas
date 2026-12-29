# Zoom lens, 11 elements, 28.8 to 101.92 mm, f/4.3 to 9

- lens: US5691851A/example-31
- source: US5691851A
- example: Example 31, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 101.92
- f_number: 4.3 to 9
- half_field_deg: 36.9 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements and 2 aspheric
surfaces. The focal length is 28.8 to 101.92 mm at f/4.3 to 9, with a half field of 36.9 to 12
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d5 | d9 | d15 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.3 | 36.9 | 2.06 | 11.63 | 2.45 | 8.24 | 8.13585 |
| 2 | 54.18 | not given | not given | 2.88 | 7.42 | 4.54 | 3.4 | 27.062594 |
| 3 | 101.92 | 9 | 12 | 1.93 | 1.23 | 7.97 | 0.72 | 55.893151 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2676.553 | 2.7 | 1.620041 / 36.3 | element 1 |
| 2 | -62.055 | d2 | air |  |
| 3 | -32.412 | 1.2 | 1.772499 / 49.6 | element 2 |
| 4 | 35.498 | 2.2 | 1.84666 / 23.8 | element 3 |
| 5 | 233.581 | d5 | air |  |
| 6 | 18.701 | 1 | 1.84666 / 23.8 | element 4 |
| 7 | 12.635 | 3.7 | 1.48749 / 70.2 | element 5 |
| 8 | -26.993 | 0.8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -24.318 | 1 | 1.805181 / 25.4 | element 6, asphere |
| 11 | -54.847 | 0.33 | air |  |
| 12 | -27.761 | 6.15 | 1.568832 / 56.3 | element 7 |
| 13 | -11.539 | 0.3 | air |  |
| 14 | -20.096 | 2.4 | 1.583126 / 59.4 | element 8, asphere |
| 15 | -14 | d15 | air |  |
| 16 | -32.265 | 2.4 | 1.84666 / 23.8 | element 9 |
| 17 | -19.601 | 0.3 | air |  |
| 18 | -38.07 | 1.3 | 1.804 / 46.6 | element 10 |
| 19 | -549.177 | 4.72 | air |  |
| 20 | -14.579 | 1.5 | 1.696797 / 55.5 | element 11 |
| 21 | 148.117 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 4.43474 | -1.30628E-04 | -1.19449E-06 | -1.10915E-08 |
| 14 | 1.23309 | 1.35869E-05 | 3.45466E-07 | 4.40662E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 31 in text.md |
| f_2 | focal length | position 2 | 54.18 | mm | 0.217 | printed | lens table of Example 31 in text.md |
| f_3 | focal length | position 3 | 101.92 | mm | 0.408 | printed | lens table of Example 31 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
