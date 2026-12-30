# Zoom lens, 12 elements, 17 mm

- lens: US6545817B2/example-3
- source: US6545817B2
- example: Example 3, in text.md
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
| 1 | 42.039 | 3 | 1.5168 / 64.2 | element 1 |
| 2 | 26.932 | 3.506 | air |  |
| 3 | 26.305 | 4 | 1.5251 / 56.38 | element 2 |
| 4 | 16 | 12.439 | air | asphere |
| 5 | 74.167 | 2.5 | 1.5168 / 64.2 | element 3 |
| 6 | 16.595 | 8.074 | air |  |
| 7 | 41.038 | 5.595 | 1.71736 / 29.5 | element 4 |
| 8 | -103.291 | 6.792 | air |  |
| 9 | -33.226 | 2.467 | 1.48749 / 70.44 | element 5 |
| 10 | -23.567 | 4.333 | air |  |
| 11 | infinity | 3.636 | air | stop |
| 12 | -27.119 | 5.659 | 1.48749 / 70.44 | element 6 |
| 13 | -11.369 | 1.8 | 1.744 / 44.9 | element 7 |
| 14 | -22.87 | 0.3 | air |  |
| 15 | -113.106 | 4.605 | 1.63854 / 55.45 | element 8 |
| 16 | -21.455 | 8.07 | air |  |
| 17 | -23.121 | 2 | 1.80518 / 25.46 | element 9 |
| 18 | 90.453 | 1.325 | air |  |
| 19 | -234.75 | 5.3 | 1.62041 / 60.34 | element 10 |
| 20 | -28.704 | 0.3 | air |  |
| 21 | 60.865 | 6.041 | 1.744 / 44.9 | element 11 |
| 22 | -80.245 | 0.3 | air |  |
| 23 | 61.671 | 4.348 | 1.62041 / 60.34 | element 12 |
| 24 | infinity | 2 | air |  |
| 25 | infinity | 21 | 1.5168 / 64.2 |  |
| 26 | infinity | 10.612205 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 5.2576E-06 | -3.7872E-08 | 1.388E-10 | -2.698E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17 | mm | 0.068 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 6, 10, 16 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
