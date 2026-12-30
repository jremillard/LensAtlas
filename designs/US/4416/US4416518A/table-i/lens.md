# Zoom lens, 9 elements, 7.95 mm, f/2

- lens: US4416518A/table-i
- source: US4416518A
- example: TABLE I and TABLE II in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.95
- f_number: 2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Philips with aspheric surfaces on the moving elements, so that each moving group is a
single lens. It is one position of an eightfold zoom for small film formats and television tubes.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 10. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.111 | 2.962 | 1.704485 / 29.88 | element 1 |
| 2 | 43.91 | 11.099 | 1.622857 / 60.11 | element 2 |
| 3 | 876.647 | 0.05 | air |  |
| 4 | 53.395 | 6.503 | 1.622857 / 60.11 | element 3 |
| 5 | 129.296 | 2.936 | air |  |
| 6 | -17.988 | 1.113 | 1.591288 / 60.94 | element 4 |
| 7 | 8.261 | 1.896 | air | asphere |
| 8 | 35.029 | 3.542 | 1.550192 / 53.17 | element 5, asphere |
| 9 | -39.013 | 59.841 | air |  |
| 10 | 25.384 | 2.982 | 1.654137 / 38.91 | element 6, asphere |
| 11 | -62.563 | 7.889 | air |  |
| 12 | 309.102 | 3.025 | 1.622857 / 60.11 | element 7 |
| 13 | -18.23 | 0.05 | air |  |
| 14 | -68.031 | 0.802 | 1.812529 / 25.3 | element 8 |
| 15 | 13.76 | 1.032 | air |  |
| 16 | 25.702 | 2.726 | 1.622857 / 60.11 | element 9 |
| 17 | -30.82 | 22.14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -1.42139 | -1.68578E-04 | 2.73671E-06 | -6.58215E-08 | 5.4659E-10 |
| 8 | -1.07632 | -1.89696E-05 | 3.04327E-07 | -5.0192E-09 | 2.90044E-11 |
| 10 | -2.90598 | -2.27969E-05 | -1.91999E-07 | 1.14049E-09 | -1.55755E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.95 | mm | 0.0318 | printed | TABLE I and TABLE II in text.md |
| bf | paraxial focus from the last surface |  | 22.14 | mm | 0.0477 | printed | TABLE I and TABLE II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives a zoom range of 7.95 to 63.5 mm; the spaces of the other positions are only a
  drawing.
- The F-number 2 is the upper end of the range 1.5 to 2 in the claims.
- C is the curvature at the vertex, lambda the conic constant K, and epsilon 2 to 5 are the terms of
  the powers 4, 6, 8 and 10. The formula itself is an image in the text; with this reading the focal
  length, the image distance and the sharpness come out right.
- The table was read by an AI from the text of the patent and traced before it was taken.
