# Zoom lens, 6 elements, 5.4 mm, f/3.18

- lens: US6229655B1/example-5
- source: US6229655B1
- example: Example 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.4
- f_number: 3.18
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 2
aspheric surfaces. The focal length is 5.4 mm at f/3.18.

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
| 1 | 10.456 | 2.128 | 1.85 / 40.04 | element 1 |
| 2 | 3.87 | 2.166 | air |  |
| 3 | 16.226 | 1.4 | 1.5251 / 56.38 | element 2, asphere |
| 4 | 6.827 | 1.322 | air |  |
| 5 | 8.144 | 1.514 | 1.8335 / 21 | element 3 |
| 6 | 13.791 | 8.994 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | 5.95 | 1.897 | 1.74989 / 51.73 | element 4 |
| 9 | -43.969 | 1.242 | air |  |
| 10 | -11.144 | 0.753 | 1.84714 / 25.28 | element 5 |
| 11 | 10.245 | 0.4 | air |  |
| 12 | 12.59 | 2.297 | 1.5251 / 56.38 | element 6, asphere |
| 13 | -6.634 | 1 | air |  |
| 14 | infinity | 3.4 | 1.54426 / 69.6 |  |
| 15 | infinity | 7.985607 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.3045E-03 | 1.1643E-05 | 5.1406E-06 |
| 12 | 0 | -2.2747E-03 | -3.6716E-06 | -3.2887E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.4 | mm | 0.051 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
