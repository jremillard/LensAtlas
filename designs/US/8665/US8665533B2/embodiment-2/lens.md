# Camera lens, 5 elements, 6.49 mm, f/3.2

- lens: US8665533B2/embodiment-2
- source: US8665533B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.49
- f_number: 3.2
- half_field_deg: 31.95
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and optical imaging device
including the same". It has 5 elements and 5 aspheric surfaces. The focal length is 6.49 mm at
f/3.2, with a half field of 31.95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 116.257 | 0.5 | 1.517 / 52.1 | element 1 |
| 2 | 4.892 | 1.144 | air |  |
| 3 | 5.798 | 1.411 | 1.821 / 24.1 | element 2, asphere |
| 4 | 7.251 | 10.433 | air | asphere |
| 5 | infinity | 0 | air | stop in the patent, stop |
| 6 | 3.904 | 1.373 | 1.768 / 49.2 | element 3, asphere |
| 7 | -18.243 | 0.2 | air |  |
| 8 | 8.345 | 0.654 | 1.821 / 24.1 | element 4, asphere |
| 9 | 2.807 | 4.671 | air | asphere |
| 10 | 300 | 1.407 | 1.883 / 40.8 | element 5 |
| 11 | -14.64 | 2.99 | air |  |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.3 | air |  |
| 14 | infinity | 0.5 | 1.517 / 64.2 |  |
| 15 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.724137 | -5.379161E-05 | -3.00235E-07 | -1.78174E-06 | 9.753703E-08 |
| 4 | -8.779591 | 2.015009E-03 | -1.757522E-04 | 6.151275E-06 | -6.577599E-08 |
| 6 | -1.106201 | 7.13652E-04 | -2.239024E-05 | -1.864413E-05 | 0 |
| 8 | 1.118837 | -4.127844E-03 | 6.558722E-04 | 0 | 0 |
| 9 | -1 | 1.414752E-03 | 1.215779E-03 | -1.505824E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.49 | mm | 0.026 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
