# Zoom lens, 11 elements, 17 mm

- lens: US6545817B2/example-5
- source: US6545817B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 11 elements and one
aspheric surface. The focal length is 17 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.374 | 3 | 1.5168 / 64.2 | element 1 |
| 2 | 30.942 | 0.3 | air |  |
| 3 | 26.713 | 4 | 1.5251 / 56.38 | element 2 |
| 4 | 17 | 14.311 | air | asphere |
| 5 | 74.182 | 2 | 1.5168 / 64.2 | element 3 |
| 6 | 21.581 | 6.79 | air |  |
| 7 | 30.234 | 6.28 | 1.7552 / 27.53 | element 4 |
| 8 | -1479.115 | 0.3 | air |  |
| 9 | 19.976 | 6.27 | 1.62041 / 60.34 | element 5 |
| 10 | 10.521 | 10.236 | air |  |
| 11 | infinity | 1.365 | air | stop |
| 12 | 41.66 | 3 | 1.7552 / 27.53 | element 6 |
| 13 | 22.664 | 7.954 | 1.5168 / 64.2 | element 7 |
| 14 | -15.965 | 5.52 | air |  |
| 15 | -23.144 | 2 | 1.7552 / 27.53 | element 8 |
| 16 | 49.157 | 2.101 | air |  |
| 17 | -122.961 | 4.639 | 1.62041 / 60.34 | element 9 |
| 18 | -28.986 | 1.011 | air |  |
| 19 | 78.746 | 6.936 | 1.62041 / 60.34 | element 10 |
| 20 | -56.38 | 2.333 | air |  |
| 21 | 60.759 | 7.653 | 1.717 / 47.98 | element 11 |
| 22 | -82.634 | 2 | air |  |
| 23 | infinity | 21 | 1.5168 / 64.2 |  |
| 24 | infinity | 9.066312 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 2.4115E-06 | -7.9813E-09 | 2.2204E-11 | -2.4829E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17 | mm | 0.068 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 6, 14, 20 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
