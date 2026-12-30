# Zoom lens, 12 elements, 17 mm

- lens: US6545817B2/example-2
- source: US6545817B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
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

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 12 elements and one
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
| 1 | 42.71 | 3 | 1.5168 / 64.2 | element 1 |
| 2 | 26.781 | 3.506 | air |  |
| 3 | 26.232 | 4 | 1.5251 / 56.38 | element 2 |
| 4 | 16 | 11.957 | air | asphere |
| 5 | 71.547 | 2 | 1.5168 / 64.2 | element 3 |
| 6 | 16.95 | 11.646 | air |  |
| 7 | 42.045 | 5.205 | 1.71736 / 29.5 | element 4 |
| 8 | -118.294 | 8.966 | air |  |
| 9 | -180.832 | 2.965 | 1.48749 / 70.44 | element 5 |
| 10 | -26.431 | 0.858 | air |  |
| 11 | infinity | 3.327 | air | stop |
| 12 | -21.103 | 5.269 | 1.48749 / 70.44 | element 6 |
| 13 | -11.418 | 1.8 | 1.744 / 44.9 | element 7 |
| 14 | -22.322 | 0.438 | air |  |
| 15 | -86.407 | 4.812 | 1.63854 / 55.45 | element 8 |
| 16 | -18.922 | 4.203 | air |  |
| 17 | -19.055 | 2 | 1.80518 / 25.46 | element 9 |
| 18 | 105.883 | 1.722 | air |  |
| 19 | -84.943 | 4.562 | 1.62041 / 60.34 | element 10 |
| 20 | -28.266 | 0.3 | air |  |
| 21 | 119.352 | 5.553 | 1.744 / 44.9 | element 11 |
| 22 | -54.424 | 4.265 | air |  |
| 23 | 45.545 | 5.355 | 1.62041 / 60.34 | element 12 |
| 24 | infinity | 2 | air |  |
| 25 | infinity | 21 | 1.5168 / 64.2 |  |
| 26 | infinity | 9.291508 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.4712E-05 | -2.3371E-08 | 1.4077E-10 | -2.1237E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17 | mm | 0.068 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 6, 16, 22 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
