# Camera lens, 4 elements, 2.551 mm, f/2.72

- lens: US8351135B2/example-3
- source: US8351135B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 4
- surfaces: conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.551
- f_number: 2.72
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 4
elements with spherical surfaces only. The focal length is 2.551 mm at f/2.72.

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
| 1 | -3.076 | 1.297 | 1.8081 / 46.6 | element 1, conic |
| 2 | -3.108 | 1.279 | air | conic |
| 3 | infinity | 0.6 | air | stop |
| 4 | 3.529 | 1.595 | 1.5362 / 56 | element 2, conic |
| 5 | -0.706 | 0.105 | air | conic |
| 6 | -0.524 | 0.56 | 1.855 / 23.8 | element 3, conic |
| 7 | -1.07 | 0.081 | air | conic |
| 8 | 1.357 | 0.702 | 1.5362 / 56 | element 4, conic |
| 9 | 1.098 | 0.896 | air | conic |
| 10 | infinity | 0.3 | 1.5182 / 64.1 |  |
| 11 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -0.5976389 |
| 2 | -2.150732 |
| 4 | 6.333006 |
| 5 | -5.157875 |
| 6 | -3.552472 |
| 7 | -4.905066 |
| 8 | -5.216663 |
| 9 | -2.696644 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.551 | mm | 0.0102 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
