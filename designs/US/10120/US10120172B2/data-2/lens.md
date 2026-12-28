# Camera lens, 9 elements, 39 mm, f/3.6

- lens: US10120172B2/data-2
- source: US10120172B2
- example: Numerical Data 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39
- f_number: 3.6
- half_field_deg: 19.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
including the same". It has 9 elements and 2 aspheric surfaces. The focal length is 39 mm at f/3.6,
with a half field of 19.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.682 | 2.75 | 1.85478 / 24.8 | element 1 |
| 2 | 117.687 | 0.8 | 1.497 / 81.5 | element 2 |
| 3 | 8.41 | 6.29 | air |  |
| 4 | -72.828 | 1.85 | 1.7725 / 49.6 | element 3 |
| 5 | -29.29 | 4.13 | air |  |
| 6 | -13.251 | 0.8 | 1.78472 / 25.7 | element 4 |
| 7 | 202.287 | 4.04 | 1.59522 / 67.7 | element 5 |
| 8 | -14.603 | 0.15 | air |  |
| 9 | 43.892 | 4.62 | 1.58313 / 59.4 | element 6, asphere |
| 10 | -15.067 | 0.5 | air | asphere |
| 11 | infinity | 2.03 | air | stop |
| 12 | -558.242 | 1.31 | 1.95906 / 17.5 | element 7 |
| 13 | -47.028 | 0.55 | 1.801 / 35 | element 8 |
| 14 | 19.493 | 10.16 | air |  |
| 15 | infinity | 15.17 | air |  |
| 16 | 674.652 | 4.9 | 1.62299 / 58.2 | element 9 |
| 17 | -32.728 | 34.46 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -2.74861E-05 | -8.78159E-08 | 0 | 0 |
| 10 | 0 | 2.05951E-05 | -8.41224E-08 | 6.16965E-10 | -3.37403E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39 | mm | 0.156 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 34.46 | mm | 0.138 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 19.3 deg | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
