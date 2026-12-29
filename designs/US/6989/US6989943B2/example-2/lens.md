# Zoom lens, 9 elements, 5.95 to 21.15 mm, f/2.88 to 5.5

- lens: US6989943B2/example-2
- source: US6989943B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.95 to 21.15
- f_number: 2.88 to 5.5
- half_field_deg: 37.4 to 12.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having zoom lens system". It has 9 elements and 2 aspheric surfaces. The focal length is 5.95 to
21.15 mm at f/2.88 to 5.5, with a half field of 37.4 to 12.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.95 | 2.88 | 37.4 | 26.07 | 4.24 | 4.52 | 1.39093 |
| 2 | 14.19 | not given | not given | 6.65 | 3.26 | 14.71 | 1.382396 |
| 3 | 21.15 | 5.5 | 12.15 | 2.2 | 3.81 | 22.81 | 1.3655 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.505 | 1.7 | 1.80238 / 40.8 | element 1 |
| 2 | 9.768 | 2.06 | air | asphere |
| 3 | 30.269 | 1 | 1.834807 / 42.7 | element 2 |
| 4 | 9.092 | 2.34 | air |  |
| 5 | 13.317 | 2.7 | 1.84666 / 23.9 | element 3 |
| 6 | 56.052 | d6 | air |  |
| 7 | infinity | 0.8 | air | stop |
| 8 | 9.093 | 2.3 | 1.583126 / 59.4 | element 4 |
| 9 | -208.028 | 1.03 | air |  |
| 10 | 10.548 | 3.22 | 1.72727 / 40.6 | element 5, asphere |
| 11 | -10.133 | 0.7 | 1.72825 / 28.5 | element 6 |
| 12 | 5.915 | d12 | air |  |
| 13 | 16.333 | 0.6 | 1.772499 / 49.6 | element 7 |
| 14 | 10.267 | 2.08 | 1.48749 / 70.2 | element 8 |
| 15 | -48.745 | d15 | air |  |
| 16 | 21.822 | 1.65 | 1.581439 / 40.8 | element 9 |
| 17 | -1220.307 | 1 | air |  |
| 18 | infinity | 2.4 | 1.51633 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.771857 | -2.03945E-05 | -1.32341E-06 | 1.04369E-08 | -1.17459E-10 |
| 10 | -0.917419 | -8.46495E-05 | -3.23223E-06 | -8.9485E-09 | -2.69598E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.95 | mm | 0.0238 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 14.19 | mm | 0.0568 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 21.15 | mm | 0.0846 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
