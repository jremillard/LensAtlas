# Zoom lens, 11 elements, 24.9 to 34 mm, f/3.6 to 4.6

- lens: US5574599A/example-14
- source: US5574599A
- example: Example 14, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.9 to 34
- f_number: 3.6 to 4.6
- half_field_deg: 41 to 36.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and zooming method". It has 11
elements and one aspheric surface. The focal length is 24.9 to 34 mm at f/3.6 to 4.6, with a half
field of 41 to 36.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d17 | d18 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 24.9 | 3.6 | 41 | 6.65 | -0.5 | 12.81 | 9.263966 |
| 2 | 29.63 | not given | not given | 4.19 | 2.73 | 8.15 | 13.903244 |
| 3 | 34 | 4.6 | 36.2 | 2.64 | 5.95 | 3.48 | 18.578293 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.73 | 1.24 | 1.834 / 37.2 | element 1 |
| 2 | 14.23 | 3.76 | air |  |
| 3 | -199.96 | 1.02 | 1.58313 / 59.4 | element 2 |
| 4 | 48.96 | 1.76 | air | asphere |
| 5 | 19.67 | 2.84 | 1.80518 / 25.4 | element 3 |
| 6 | 40.89 | d6 | air |  |
| 7 | 52.66 | 1.9 | 1.60738 / 56.8 | element 4 |
| 8 | -36.42 | 1.24 | air |  |
| 9 | infinity | 0.46 | air | stop |
| 10 | 17.66 | 4.58 | 1.6393 / 44.9 | element 5 |
| 11 | -12.85 | 2.1 | 1.8061 / 41 | element 6 |
| 12 | 52.95 | 0.16 | air |  |
| 13 | 25.98 | 3.27 | 1.6968 / 55.5 | element 7 |
| 14 | -29.01 | 0.85 | 1.80518 / 25.4 | element 8 |
| 15 | 16.7 | 1.15 | air |  |
| 16 | 407.9 | 1.9 | 1.6668 / 33 | element 9 |
| 17 | -17.39 | d17 | air |  |
| 18 | infinity | d18 | air |  |
| 19 | -33.35 | 1.91 | 1.69895 / 30.1 | element 10 |
| 20 | -22.48 | 3.14 | air |  |
| 21 | -12.96 | 0.92 | 1.713 / 53.8 | element 11 |
| 22 | -30.45 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.76E-05 | -1.57E-07 | 2.15E-09 | -8.64E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.9 | mm | 0.0996 | printed | lens table of Example 14 in text.md |
| f_2 | focal length | position 2 | 29.63 | mm | 0.119 | printed | lens table of Example 14 in text.md |
| f_3 | focal length | position 3 | 34 | mm | 0.136 | printed | lens table of Example 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
