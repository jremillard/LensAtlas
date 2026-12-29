# Zoom lens, 8 elements, 39.17 to 104.86 mm, f/3.9 to 8.3

- lens: US5831772A/example-5
- source: US5831772A
- example: Example 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.17 to 104.86
- f_number: 3.9 to 8.3
- half_field_deg: 28.9 to 11.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 8 elements and one
aspheric surface. The focal length is 39.17 to 104.86 mm at f/3.9 to 8.3, with a half field of 28.9
to 11.65 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 39.17 | 3.9 | 28.9 | 4.06 | 17.37 | 5.788398 |
| 2 | 64.84 | not given | not given | 11.04 | 7.76 | 26.28829 |
| 3 | 104.86 | 8.3 | 11.65 | 17.17 | 1.14 | 55.998748 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -46 | 1.2 | 1.80518 / 25.4 | element 1 |
| 2 | -88.96 | 0.15 | air |  |
| 3 | 31.29 | 3 | 1.48749 / 70.2 | element 2 |
| 4 | -71.32 | d4 | air |  |
| 5 | infinity | 2 | air | stop |
| 6 | -19.63 | 0.6 | 1.60311 / 60.7 | element 3 |
| 7 | 13.63 | 1.75 | 1.834 / 37.2 | element 4 |
| 8 | 142.88 | 4.14 | air |  |
| 9 | 25.17 | 1.1 | 1.72825 / 28.5 | element 5 |
| 10 | 11.07 | 4.8 | 1.58313 / 59.4 | element 6 |
| 11 | -24.07 | d11 | air | asphere |
| 12 | -17.15 | 3.2 | 1.84666 / 23.8 | element 7 |
| 13 | -15.91 | 3.4 | air |  |
| 14 | -18.92 | 1.7 | 1.713 / 53.8 | element 8 |
| 15 | 453.5 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0.187 | 3.85E-05 | 1.35E-08 | 8.86E-11 | 6.34E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.17 | mm | 0.157 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 64.84 | mm | 0.259 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 104.86 | mm | 0.419 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
