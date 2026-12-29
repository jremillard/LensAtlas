# Zoom lens, 14 elements, 29.25 to 101 mm, f/3.6 to 8.2

- lens: US5691851A/example-2
- source: US5691851A
- example: Example 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.25 to 101
- f_number: 3.6 to 8.2
- half_field_deg: 36.5 to 12.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements and one
aspheric surface. The focal length is 29.25 to 101 mm at f/3.6 to 8.2, with a half field of 36.5 to
12.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d8 | d10 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29.25 | 3.6 | 36.5 | 8.06 | 0.8 | 2.6 | 12.31 | 4.705114 |
| 2 | 54.3 | not given | not given | 4.58 | 4.28 | 11.52 | 5.61 | 21.68406 |
| 3 | 101 | 8.2 | 12.1 | 0.94 | 7.92 | 20.99 | 0.92 | 48.19183 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -136.48 | 1.3 | 1.804 / 46.6 | element 1 |
| 2 | 44.39 | 0.41 | air |  |
| 3 | 53.68 | 3 | 1.80518 / 25.4 | element 2 |
| 4 | -226.68 | 1.1 | 1.66998 / 39.3 | element 3 |
| 5 | 35.15 | d5 | air |  |
| 6 | 36.05 | 1 | 1.84666 / 23.8 | element 4 |
| 7 | 22.91 | 2.7 | 1.48749 / 70.2 | element 5 |
| 8 | -148.68 | d8 | air |  |
| 9 | 29.98 | 2.8 | 1.56873 / 63.2 | element 6 |
| 10 | -61.97 | d10 | air |  |
| 11 | -20.25 | 0.87 | 1.64769 / 33.8 | element 7 |
| 12 | -96.09 | 1 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | -49.89 | 0.78 | 1.48749 / 70.2 | element 8 |
| 15 | 41.4 | 2.1 | 1.84666 / 23.8 | element 9 |
| 16 | -42.55 | 5.6 | air |  |
| 17 | 31.32 | 1.1 | 1.84666 / 23.8 | element 10 |
| 18 | 12.25 | 5.5 | 1.58313 / 59.4 | element 11 |
| 19 | -25.47 | d19 | air | asphere |
| 20 | -31.7 | 3.5 | 1.84666 / 23.8 | element 12 |
| 21 | -17.94 | 0.2 | air |  |
| 22 | -22.1 | 1.3 | 1.8061 / 41 | element 13 |
| 23 | -317.84 | 4.89 | air |  |
| 24 | -18.1 | 1.5 | 1.7859 / 44.2 | element 14 |
| 25 | -63.65 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | -0.181 | 8.6E-06 | 9.07E-08 | -1.91E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.25 | mm | 0.117 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 54.3 | mm | 0.217 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 101 | mm | 0.404 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
