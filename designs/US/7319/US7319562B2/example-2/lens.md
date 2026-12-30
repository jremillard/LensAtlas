# Zoom lens, 8 elements, 6.15 to 29.41 mm, f/3.6 to 6.31

- lens: US7319562B2/example-2
- source: US7319562B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.15 to 29.41
- f_number: 3.6 to 6.31
- half_field_deg: 28.55 to 6.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the zoom lens system". It has 8 elements and 3 aspheric surfaces. The focal length is 6.15
to 29.41 mm at f/3.6 to 6.31, with a half field of 28.55 to 6.5 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.15 | 3.6 | 28.55 | 0.6 | 14 | 4.82 | 1.44 | 1.265484 |
| 2 | 16.67 | not given | not given | 9.31 | 3.77 | 8.56 | 2.48 | 1.262453 |
| 3 | 29.41 | 6.31 | 6.5 | 12.88 | 0.4 | 14.1 | 1.73 | 1.261663 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.243 | 0.8 | 1.84666 / 23.9 | element 1 |
| 2 | 16.487 | 3.2 | 1.772499 / 49.6 | element 2 |
| 3 | 319.961 | d3 | air |  |
| 4 | 223.029 | 1.2 | 1.86153 / 40.4 | element 3 |
| 5 | 5.25 | 1.88 | air | asphere |
| 6 | 7.696 | 1.9 | 1.92286 / 18.9 | element 4 |
| 7 | 12.255 | d7 | air |  |
| 8 | 7.056 | 2.3 | 1.603112 / 60.6 | element 5 |
| 9 | -27.965 | 0.1 | air |  |
| 10 | 4.629 | 1.4 | 1.51633 / 64.1 | element 6, asphere |
| 11 | 7.023 | 1 | 1.92286 / 18.9 | element 7 |
| 12 | 3.59 | d12 | air |  |
| 13 | 10.54 | 2.2 | 1.7433 / 49.3 | element 8, asphere |
| 14 | 143.641 | d14 | air |  |
| 15 | infinity | 1.3 | 1.51633 / 64.1 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -0.959561 | 5.02248E-04 | 9.61875E-06 | -4.59901E-08 | 2.29715E-09 |
| 10 | 0 | -7.1975E-04 | -3.33257E-05 | -5.06616E-06 | 0 |
| 13 | 0 | -2.1052E-05 | 3.10586E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.15 | mm | 0.0246 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 16.67 | mm | 0.0667 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 29.41 | mm | 0.118 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
