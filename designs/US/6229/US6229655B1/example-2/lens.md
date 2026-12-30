# Zoom lens, 6 elements, 5.4 mm, f/2.96

- lens: US6229655B1/example-2
- source: US6229655B1
- example: Example 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.4
- f_number: 2.96
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 3
aspheric surfaces. The focal length is 5.4 mm at f/2.96.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.26 | 0.65 | 1.53359 / 64.66 | element 1 |
| 2 | 6.334 | 2.341 | air |  |
| 3 | 24.115 | 1.4 | 1.5251 / 56.38 | element 2, asphere |
| 4 | 5.871 | 1.561 | air |  |
| 5 | 6.894 | 2.091 | 1.5834 / 30.23 | element 3 |
| 6 | 13.124 | 14.102 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | 5.164 | 2.262 | 1.61555 / 57.97 | element 4 |
| 9 | -9.593 | 0.479 | air |  |
| 10 | -5.666 | 1.472 | 1.5834 / 30.23 | element 5, asphere |
| 11 | 9.833 | 0.604 | air |  |
| 12 | 22.822 | 1.943 | 1.5251 / 56.38 | element 6, asphere |
| 13 | -8.802 | 1 | air |  |
| 14 | infinity | 3.4 | 1.54426 / 69.6 |  |
| 15 | infinity | 5.69422 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.6907E-04 | 3.5415E-06 | 8.0238E-08 |
| 10 | 0 | 7.9103E-04 | 2.4186E-05 | 3.0525E-06 |
| 12 | 0 | -2.5573E-03 | -1.5034E-06 | -1.8614E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.4 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
