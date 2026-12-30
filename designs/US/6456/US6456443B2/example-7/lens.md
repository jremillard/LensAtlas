# Zoom lens, 7 elements, 5.4 mm, f/2.73

- lens: US6456443B2/example-7
- source: US6456443B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.4
- f_number: 2.73
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 7 elements and one
aspheric surface. The focal length is 5.4 mm at f/2.73.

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
| 1 | 14.718 | 0.65 | 1.7545 / 51.57 | element 1 |
| 2 | 6.639 | 1.307 | air |  |
| 3 | 11.594 | 1.4 | 1.5251 / 56.38 | element 2, asphere |
| 4 | 5.294 | 1.465 | air |  |
| 5 | 6.937 | 1.858 | 1.84759 / 26.85 | element 3 |
| 6 | 10.034 | 10.621 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | 6.969 | 2.905 | 1.85 / 40.04 | element 4 |
| 9 | -11.743 | 0.21 | air |  |
| 10 | -8.399 | 1.855 | 1.72131 / 25.51 | element 5 |
| 11 | 5.522 | 0.4 | air |  |
| 12 | 11.032 | 2.012 | 1.7545 / 51.57 | element 6 |
| 13 | -21.657 | 1 | air |  |
| 14 | 8.536 | 3.241 | 1.5251 / 56.38 | element 7 |
| 15 | 29.006 | 0.676 | air |  |
| 16 | infinity | 3.4 | 1.54426 / 69.6 |  |
| 17 | infinity | 2.023732 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 3.5342E-04 | 7.1258E-07 | 3.3647E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.4 | mm | 0.051 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
