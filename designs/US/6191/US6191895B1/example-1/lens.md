# Zoom lens for video cameras, 10 elements, 5.1 to 48.7 mm, f/2.51 to 4.1

- lens: US6191895B1/example-1
- source: US6191895B1
- example: Example 1, table 1, in text.md
- type: zoom lens for video cameras
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 48.7
- f_number: 2.51 to 4.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for video cameras by Minolta Co., Ltd. from the patent "Zoom lens system". It has 10
elements and 5 aspheric surfaces. The focal length is 5.1 to 48.7 mm at f/2.51 to 4.1. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d10 | d17 | d19 |
|---|---|---|---|---|---|---|
| 1 | 5.1 | 2.51 | 0.5 | 9.79 | 5.48 | 4.436798 |
| 2 | 16 | 3.35 | 11.79 | 4.1 | 5.88 | 9.109198 |
| 3 | 48.7 | 4.1 | 20.23 | 0.5 | 6.95 | 12.60344 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.485 | 0.6 | 1.846786 / 24.19 | element 1 |
| 2 | 25.18 | 2.67 | 1.603339 / 58.77 | element 2 |
| 3 | -240.738 | 0.1 | air |  |
| 4 | 22.073 | 1.88 | 1.48749 / 70.44 | element 3 |
| 5 | 64.949 | d5 | air |  |
| 6 | 38.754 | 0.6 | 1.48749 / 70.44 | element 4, asphere |
| 7 | 5.348 | 4.28 | air |  |
| 8 | -5.604 | 0.6 | 1.7545 / 51.57 | element 5 |
| 9 | 12.082 | 1.08 | 1.82357 / 23.26 | element 6 |
| 10 | -26.998 | d10 | air |  |
| 11 | infinity | 0.1 | air | stop |
| 12 | 5.671 | 1.63 | 1.67876 / 54.55 | element 7, asphere |
| 13 | -39.435 | 0.59 | air | asphere |
| 14 | 21.973 | 0.6 | 1.848145 / 29.07 | element 8 |
| 15 | 4.727 | 0.16 | air |  |
| 16 | 5.089 | 1.78 | 1.48749 / 70.44 | element 9 |
| 17 | -13.897 | d17 | air |  |
| 18 | -27.403 | 2 | 1.686987 / 54.17 | element 10, asphere |
| 19 | -26.152 | d19 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 3.35912E-04 | -4.28882E-06 | 3.21401E-07 | -1.00459E-08 | 1.60788E-10 |
| 12 | 0 | -4.31487E-04 | -5.81698E-06 | -2.77738E-07 | -1.56834E-08 | -1.14364E-10 |
| 13 | 0 | 4.57854E-04 | -3.77256E-06 | -1.65743E-07 | -1.25149E-08 | -2.98557E-10 |
| 18 | 0 | -2.37217E-03 | -1.13408E-04 | 3.9158E-06 | -7.54419E-07 | 1.09256E-08 |
| 19 | 0 | -1.85727E-03 | -2.32142E-05 | -3.49611E-06 | 3.43249E-07 | -1.40106E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.0204 | printed | Example 1, table 1, in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | Example 1, table 1, in text.md |
| f_3 | focal length | position 3 | 48.7 | mm | 0.195 | printed | Example 1, table 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A glass plate 3.40 mm thick stands behind the last space (surfaces 20 and 21, a filter in front of
  the sensor). The patent prints no index for it, so it is left out here.
- Example 2 is left out: its focal lengths come out 4 to 9 % too short and the image wanders by 3.6
  mm, no single number explains it.
- **Misprint corrected:** the thickness d8 is printed 0.80. With 0.60, as in the other three
  examples, the focal lengths are right within 0.4 %; with 0.80 they are 1 to 4 % too short.
- The table was read by an AI from the text of the patent and traced before it was taken.
