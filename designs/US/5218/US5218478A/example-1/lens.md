# Zoom lens, 4 elements, 36.19 to 68.04 mm, f/7.15 to 13.4

- lens: US5218478A/example-1
- source: US5218478A
- example: Example 1, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.19 to 68.04
- f_number: 7.15 to 13.4
- half_field_deg: 30.8 to 17.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Small-sized zoom lens". It has 4 elements and
one aspheric surface. The focal length is 36.19 to 68.04 mm at f/7.15 to 13.4, with a half field of
30.8 to 17.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d9 |
|---|---|---|---|---|---|
| 1 | 36.19 | 7.15 | 30.8 | 19.93 | 5.217337 |
| 2 | 52.12 | not given | not given | 8.54 | 24.743103 |
| 3 | 68.04 | 13.4 | 17.6 | 2.48 | 44.269727 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.03 | 1.5 | 1.58376 / 30.2 | element 1, asphere |
| 2 | 19.33 | 10.72 | air |  |
| 3 | 50.21 | 3 | 1.48749 / 70.2 | element 2 |
| 4 | -16.78 | 4.69 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -69.26 | 3 | 1.60311 / 60.7 | element 3 |
| 7 | -24.34 | 4.89 | air |  |
| 8 | -18.27 | 2 | 1.79952 / 42.2 | element 4 |
| 9 | 7480.58 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.74E-05 | -2.77E-07 | 1.23E-09 | -1.24E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.19 | mm | 0.145 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 52.12 | mm | 0.208 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 68.04 | mm | 0.272 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
