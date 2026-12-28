# Wide-angle lens, 9 elements, 20 mm, f/2.12

- lens: US9753250B2/example-4
- source: US9753250B2
- example: Example 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20
- f_number: 2.12
- half_field_deg: 50.24
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Wide angle lens and image pickup apparatus
using the same". It has 9 elements and 5 aspheric surfaces. The focal length is 20 mm at f/2.12,
with a half field of 50.24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.24 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.966 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 15.651 | 9.92 | air |  |
| 3 | 104.705 | 1.5 | 1.497 / 81.54 | element 2 |
| 4 | 18.178 | 10.02 | air |  |
| 5 | 34.233 | 3.11 | 1.85135 / 40.1 | element 3 |
| 6 | 139.362 | 8.13 | air |  |
| 7 | -49.466 | 1.88 | 1.76182 / 26.52 | element 4 |
| 8 | 64.5 | 4.76 | 1.72916 / 54.68 | element 5 |
| 9 | -26.988 | 0.15 | air |  |
| 10 | 28.752 | 3.12 | 1.59282 / 68.63 | element 6, asphere |
| 11 | -233.242 | 1 | air |  |
| 12 | infinity | 4 | air | stop |
| 13 | 122.104 | 1.2 | 1.58313 / 59.38 | element 7, asphere |
| 14 | 26.218 | 8.59 | air | asphere |
| 15 | 43.419 | 6.98 | 1.59201 / 67.02 | element 8, asphere |
| 16 | -18.095 | 0.15 | air | asphere |
| 17 | -54.413 | 1.5 | 1.68893 / 31.07 | element 9 |
| 18 | 42.963 | 16.98 | air |  |
| 19 | infinity | 2.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 10 | 0 | -1.12227E-05 | -1.25078E-08 |
| 13 | 0 | 7.46022E-05 | -4.51838E-07 |
| 14 | 0 | 8.01658E-05 | -3.53851E-07 |
| 15 | 0 | -3.48893E-05 | 0 |
| 16 | 0 | 2.30001E-05 | -4.45709E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20 | mm | 0.08 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.24 deg | 21.633 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
