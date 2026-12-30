# Zoom lens, 6 elements, 5.4 mm, f/2.96

- lens: US6229655B1/example-1
- source: US6229655B1
- example: Example 1, in text.md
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

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 2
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
| 1 | 11.333 | 0.779 | 1.85 / 40.04 | element 1 |
| 2 | 6.007 | 1.94 | air |  |
| 3 | 17.418 | 1.4 | 1.5251 / 56.38 | element 2, asphere |
| 4 | 6.396 | 1.895 | air |  |
| 5 | 7.432 | 1.763 | 1.84666 / 23.82 | element 3 |
| 6 | 10.246 | 13.009 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | 5.989 | 1.829 | 1.7545 / 51.57 | element 4 |
| 9 | -125.715 | 1.268 | air |  |
| 10 | -12.153 | 0.635 | 1.75 / 25.14 | element 5 |
| 11 | 9.023 | 0.447 | air |  |
| 12 | 13.01 | 2.293 | 1.5251 / 56.38 | element 6, asphere |
| 13 | -6.778 | 1 | air |  |
| 14 | infinity | 3.4 | 1.54426 / 69.6 |  |
| 15 | infinity | 6.342539 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 2.1447E-04 | 5.0169E-06 | 1.4584E-07 |
| 12 | 0 | -2.0572E-03 | -4.2994E-06 | -3.2617E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.4 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
