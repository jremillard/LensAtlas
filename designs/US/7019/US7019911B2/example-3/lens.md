# Zoom lens, 6 elements, 6.12 to 23 mm, f/2.6 to 5.6

- lens: US7019911B2/example-3
- source: US7019911B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.12 to 23
- f_number: 2.6 to 5.6
- half_field_deg: 30.1 to 8.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having the same". It has 6 elements and 2 aspheric surfaces. The focal length is 6.12 to 23 mm at
f/2.6 to 5.6, with a half field of 30.1 to 8.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 6.12 | 2.6 | 30.1 | 16 | 6.21 | 3.76 | 0.87511 |
| 2 | 11.84 | not given | not given | 4.29 | 9.31 | 6.74 | 0.870827 |
| 3 | 23 | 5.6 | 8.75 | 1.52 | 27.3 | 1.67 | 0.83808 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.462 | 1.3 | 1.68343 / 52.4 | element 1 |
| 2 | 4.79 | 1.9 | air | asphere |
| 3 | 7.607 | 1.6 | 1.76182 / 26.5 | element 2 |
| 4 | 13.722 | d4 | air |  |
| 5 | infinity | 0.64 | air | stop |
| 6 | 4.715 | 2.25 | 1.80238 / 40.7 | element 3, asphere |
| 7 | 31.015 | 0.55 | 1.80518 / 25.4 | element 4 |
| 8 | 4.09 | 0.7 | air |  |
| 9 | 14.127 | 1.45 | 1.60311 / 60.6 | element 5 |
| 10 | -16.232 | d10 | air |  |
| 11 | 17.96 | 1.6 | 1.48749 / 70.2 | element 6 |
| 12 | -35.631 | d12 | air |  |
| 13 | infinity | 2 | 1.54427 / 70.6 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.58884 | 1.21851E-03 | -5.16576E-06 | 1.94233E-07 | 5.32019E-09 |
| 6 | -0.368649 | 1.42548E-05 | 3.14446E-06 | -2.37539E-09 | 5.32019E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.12 | mm | 0.0245 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 11.84 | mm | 0.0474 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 23 | mm | 0.092 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
