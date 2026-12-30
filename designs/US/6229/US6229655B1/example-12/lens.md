# Zoom lens, 7 elements, 5.4 mm, f/2.55

- lens: US6229655B1/example-12
- source: US6229655B1
- example: Example 12, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.4
- f_number: 2.55
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 7 elements and 3
aspheric surfaces. The focal length is 5.4 mm at f/2.55.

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
| 1 | 64.355 | 0.65 | 1.48749 / 70.44 | element 1 |
| 2 | 9.616 | 1.136 | air |  |
| 3 | 15.072 | 1.4 | 1.5251 / 56.38 | element 2, asphere |
| 4 | 6.352 | 1.939 | air |  |
| 5 | 8.584 | 2.06 | 1.84877 / 32.01 | element 3 |
| 6 | 12.547 | 15.531 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | 5.666 | 3.346 | 1.7545 / 51.57 | element 4 |
| 9 | -8.847 | 0.1 | air |  |
| 10 | -7.39 | 0.6 | 1.5834 / 30.23 | element 5 |
| 11 | 4.818 | 0.4 | air |  |
| 12 | 6.048 | 2.459 | 1.5251 / 56.38 | element 6, asphere |
| 13 | 9.906 | 1 | air |  |
| 14 | 11.941 | 1.979 | 1.5251 / 56.38 | element 7 |
| 15 | -29.235 | 0.5 | air | asphere |
| 16 | infinity | 3.4 | 1.54426 / 69.6 |  |
| 17 | infinity | 2.038403 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.7978E-04 | -3.0828E-07 | 7.1904E-08 |
| 12 | 0 | -1.8066E-03 | -5.4257E-05 | -7.6508E-06 |
| 15 | 0 | 2.9756E-04 | -6.2953E-06 | -7.7785E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.4 | mm | 0.051 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
