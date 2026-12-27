# Camera lens, 4 elements, 2.641 mm, f/2.93

- lens: US8199416B2/example-6
- source: US8199416B2
- example: Example 6, TABLE-US-00016 in text.md
- type: camera lens
- elements: 4
- surfaces: conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.641
- f_number: 2.93
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 4
elements with spherical surfaces only. The focal length is 2.641 mm at f/2.93.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.439 | 0.84 | 1.8881 / 40.8 | element 1, conic |
| 2 | -2.526 | 1.087 | air | conic |
| 3 | infinity | 0.035 | air | stop |
| 4 | 4.431 | 1.713 | 1.5661 / 60.7 | element 2, conic |
| 5 | -1.34 | 0.32 | air | conic |
| 6 | -0.52 | 0.388 | 1.855 / 23.8 | element 3, conic |
| 7 | -1.022 | 0.091 | air | conic |
| 8 | 1.629 | 1.068 | 1.6998 / 55.5 | element 4, conic |
| 9 | 5.027 | 0.471 | air | conic |
| 10 | infinity | 0.98 | 1.5182 / 64.1 |  |
| 11 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -1.0900547 |
| 2 | -2.216693 |
| 4 | -3.119 |
| 5 | -2.782157 |
| 6 | -1.9651467 |
| 7 | -3.682487 |
| 8 | -0.545459 |
| 9 | 1.896911 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.641 | mm | 0.0106 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
