# Zoom lens, 14 elements, 28.84 to 89.41 mm, f/3.8 to 8.2

- lens: US5691851A/example-5
- source: US5691851A
- example: Example 5, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 89.41
- f_number: 3.8 to 8.2
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements and one
aspheric surface. The focal length is 28.84 to 89.41 mm at f/3.8 to 8.2, with a half field of 36.9
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d5 | d10 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.84 | 3.8 | 36.9 | 1.53 | 5.87 | 2.6 | 11.67 | 4.285763 |
| 2 | 50.48 | not given | not given | 4.05 | 3.35 | 11.33 | 5.58 | 20.47072 |
| 3 | 89.41 | 8.2 | not given | 6.28 | 1.12 | 24.44 | 1.12 | 42.502966 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -217.48 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | -103 | 1.2 | 1.6968 / 55.5 | element 2 |
| 3 | 48.69 | d3 | air |  |
| 4 | 154.19 | 1.3 | 1.65844 / 50.9 | element 3 |
| 5 | 37.47 | d5 | air |  |
| 6 | 29.87 | 1 | 1.84666 / 23.8 | element 4 |
| 7 | 23.19 | 2.9 | 1.48749 / 70.2 | element 5 |
| 8 | -101.43 | 0.3 | air |  |
| 9 | 33.35 | 2.3 | 1.60311 / 60.7 | element 6 |
| 10 | -173.29 | d10 | air |  |
| 11 | -17.33 | 0.87 | 1.64769 / 33.8 | element 7 |
| 12 | -64.01 | 1 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | -1012.52 | 0.7 | 1.48749 / 70.2 | element 8 |
| 15 | 39.15 | 1.8 | 1.84666 / 23.8 | element 9 |
| 16 | -37.96 | 5.17 | air |  |
| 17 | 40.91 | 1.1 | 1.84666 / 23.8 | element 10 |
| 18 | 11.63 | 5.6 | 1.58313 / 59.4 | element 11 |
| 19 | -23.69 | d19 | air | asphere |
| 20 | -29.78 | 3.6 | 1.84666 / 23.8 | element 12 |
| 21 | -18.07 | 0.2 | air |  |
| 22 | -22.1 | 1.3 | 1.7432 / 49.3 | element 13 |
| 23 | 634.28 | 4.38 | air |  |
| 24 | -22.75 | 1.5 | 1.72916 / 54.7 | element 14 |
| 25 | -113.54 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | -0.196 | 1.09E-05 | 8.05E-08 | -2.53E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 50.48 | mm | 0.202 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 89.41 | mm | 0.358 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
