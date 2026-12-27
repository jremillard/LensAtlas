# Camera lens, 9 elements, 3.8 mm, f/1.8

- lens: US8654450B2/table-16
- source: US8654450B2
- example: Table 16, TABLE-US-00016 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.8
- f_number: 1.8
- half_field_deg: 33.05
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Techwin Co., Ltd. from the patent "Zooms lens system and photographing
apparatus including the same". It has 9 elements and 3 aspheric surfaces. The focal length is 3.8 mm
at f/1.8, with a half field of 33.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.0476 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.145 | 0.65 | 1.8467 / 23.7848 | element 1 |
| 2 | 8.9801 | 2.9078 | air |  |
| 3 | infinity | 5.5 | 1.9229 / 20.8804 |  |
| 4 | infinity | 0 | air |  |
| 5 | infinity | 5.5 | 1.9229 / 20.8804 |  |
| 6 | infinity | 0.1 | air |  |
| 7 | 21.2377 | 2.6221 | 1.6465 / 58.6331 | element 2, asphere |
| 8 | -16.0227 | 0.65 | air |  |
| 9 | -19.3759 | 0.65 | 1.883 / 40.8054 | element 3 |
| 10 | 10.9427 | 0.8608 | air |  |
| 11 | -66.5819 | 0.65 | 1.618 / 63.3959 | element 4 |
| 12 | 7.0727 | 1.5623 | 1.9229 / 20.8804 | element 5 |
| 13 | 21.5794 | 13.128 | air |  |
| 14 | infinity | 0.35 | air | stop |
| 15 | 8.7878 | 2.6775 | 1.6465 / 47.2777 | element 6 |
| 16 | -8.235 | 0.8 | 1.9037 / 31.315 | element 7 |
| 17 | -778.8869 | 4.5474 | air |  |
| 18 | 4.4946 | 3.0677 | 1.6152 / 63.5041 | element 8 |
| 19 | -72.2204 | 0.8777 | air |  |
| 20 | -45.2213 | 0.9468 | 1.817 / 24.2 | element 9, asphere |
| 21 | 7.993 | 3.4124 | air | asphere |
| 22 | infinity | 2.12 | 1.5168 / 64.1983 |  |
| 23 | infinity | 1.4195 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -1.208 | -1.7649E-05 | -1.9219E-07 | 4.4435E-09 | -4.2123E-11 |
| 20 | 10 | -2.7869E-03 | 1.6765E-04 | -9.2097E-06 | -2.0809E-07 |
| 21 | 1.9975 | 1.1442E-03 | 3.4641E-04 | 2.7654E-05 | -6.634E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
