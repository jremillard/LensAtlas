# Camera lens, 4 elements, 2.553 mm, f/2.79

- lens: US8351135B2/example-2
- source: US8351135B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 4
- surfaces: conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.553
- f_number: 2.79
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 4
elements with spherical surfaces only. The focal length is 2.553 mm at f/2.79.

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
| 1 | -3.116 | 2.497 | 1.5362 / 56 | element 1, conic |
| 2 | -3.276 | 1.476 | air | conic |
| 3 | infinity | 0.149 | air | stop |
| 4 | 5.549 | 2.3 | 1.5362 / 56 | element 2, conic |
| 5 | -0.705 | 0.089 | air | conic |
| 6 | -0.467 | 0.351 | 1.6381 / 23.2 | element 3, conic |
| 7 | -0.748 | 0.094 | air | conic |
| 8 | 2.944 | 0.7 | 1.5362 / 56 | element 4, conic |
| 9 | 1.198 | 1.027 | air | conic |
| 10 | infinity | 0.3 | 1.5182 / 64.1 |  |
| 11 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -0.6081996 |
| 2 | -1.2289463 |
| 4 | 32.64977 |
| 5 | -4.382133 |
| 6 | -3.138252 |
| 7 | -4.230202 |
| 8 | -11.00011 |
| 9 | -1.07256099 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.553 | mm | 0.0102 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
