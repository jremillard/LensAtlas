# Zoom lens, 10 elements, 28.8 to 77.01 mm, f/3.5 to 4.5

- lens: US5576890A/example-2
- source: US5576890A
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 77.01
- f_number: 3.5 to 4.5
- half_field_deg: 36.9 to 15.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and one
aspheric surface. The focal length is 28.8 to 77.01 mm at f/3.5 to 4.5, with a half field of 36.9 to
15.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.5 | 36.9 | 39.81 | 2.34 | 17.95 | 41.297598 |
| 2 | 52.3 | not given | not given | 11.56 | 10.34 | 9.95 | 49.30565 |
| 3 | 77.01 | 4.5 | 15.7 | 1.01 | 18.34 | 1.95 | 57.318735 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.29 | 1.8 | 1.7725 / 49.6 | element 1 |
| 2 | 26.715 | 6.9 | air |  |
| 3 | 3674.837 | 1.6 | 1.7725 / 49.6 | element 2 |
| 4 | 37.386 | 0.1 | air |  |
| 5 | 31.958 | 3.9 | 1.80518 / 25.4 | element 3 |
| 6 | 69.851 | d6 | air |  |
| 7 | 62.034 | 1.5 | 1.84666 / 23.9 | element 4 |
| 8 | 25.952 | 0.07 | air |  |
| 9 | 26.641 | 4 | 1.6968 / 55.5 | element 5 |
| 10 | -110.081 | 0.1 | air |  |
| 11 | 31.365 | 3.15 | 1.6968 / 55.5 | element 6 |
| 12 | -395.214 | d12 | air |  |
| 13 | infinity | 1.75 | air | stop |
| 14 | -55.195 | 2.1 | 1.80518 / 25.4 | element 7 |
| 15 | -25.214 | 1.3 | 1.60311 / 60.7 | element 8 |
| 16 | 38.462 | d16 | air |  |
| 17 | 78.946 | 1.3 | 1.80518 / 25.4 | element 9 |
| 18 | 26.654 | 0.42 | air |  |
| 19 | 29.35 | 5 | 1.58313 / 59.4 | element 10 |
| 20 | -44.797 | d20 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | 0 | 4.54988E-06 | 3.91367E-09 | 1.11697E-10 | -6.30557E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 52.3 | mm | 0.209 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 77.01 | mm | 0.308 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
