# Zoom lens, 6 elements, 39.14 to 77.81 mm, f/4.66 to 9.26

- lens: US5798873A/example-1
- source: US5798873A
- example: Example 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.14 to 77.81
- f_number: 4.66 to 9.26
- half_field_deg: 28.95 to 15.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Small-sized zoom lens". It has 6 elements and
one aspheric surface. The focal length is 39.14 to 77.81 mm at f/4.66 to 9.26, with a half field of
28.95 to 15.55 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 39.14 | 4.66 | 28.95 | 9.47 | 11.696272 |
| 2 | 50.99 | not given | not given | 6.03 | 22.317559 |
| 3 | 77.81 | 9.26 | 15.55 | 2.11 | 46.395763 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.59 | 2 | 1.57098 / 50.8 | element 1 |
| 2 | 82.98 | 1 | air |  |
| 3 | -17.03 | 3.29 | 1.834 / 37.2 | element 2 |
| 4 | 22.17 | 0.2 | air |  |
| 5 | 37.75 | 3.52 | 1.48749 / 70.2 | element 3 |
| 6 | -16.01 | 0.15 | air |  |
| 7 | 42.22 | 2.3 | 1.53256 / 45.9 | element 4 |
| 8 | -17.95 | 1.2 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -40.99 | 2 | 1.58306 / 30.2 | element 5, asphere |
| 11 | -30.26 | 6 | air |  |
| 12 | -10.14 | 1.1 | 1.69679 / 55.5 | element 6 |
| 13 | -38.76 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 5.684E-05 | 5.004E-07 | 2.766E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.14 | mm | 0.157 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 50.99 | mm | 0.204 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 77.81 | mm | 0.311 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
