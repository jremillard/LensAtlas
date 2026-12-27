# Camera lens, 13 elements, 87.5 mm, f/1.86

- lens: US12800889B2/example-4
- source: US12800889B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 87.5
- f_number: 1.86
- half_field_deg: 21.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and
method for manufacturing the zoom optical system". It has 13 elements and 2 aspheric surfaces. The
focal length is 87.5 mm at f/1.86, with a half field of 21.6 degrees.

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
- Half field: 21.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.389 | 6.93 | 1.84666 / 23.8 | element 1 |
| 2 | 168.915 | 0.2 | air |  |
| 3 | 46.629 | 7.713 | 1.59319 / 67.9 | element 2 |
| 4 | 20954.696 | 2 | 1.84666 / 23.8 | element 3 |
| 5 | 30.529 | 2.967 | air |  |
| 6 | 40.993 | 5.299 | 1.59319 / 67.9 | element 4 |
| 7 | 183.696 | 2.689 | air |  |
| 8 | 389.304 | 3.072 | 1.945944 / 18 | element 5 |
| 9 | -93.28 | 1.1 | 1.85 / 27 | element 6 |
| 10 | 60.942 | 13.153 | air |  |
| 11 | infinity | 4.613 | air | stop |
| 12 | -40.799 | 1.1 | 1.72 / 43.6 | element 7 |
| 13 | 6130.299 | 0.2 | air |  |
| 14 | 65.875 | 6.929 | 1.6968 / 55.5 | element 8 |
| 15 | -87.261 | 7.752 | air |  |
| 16 | 234.1 | 7.362 | 1.7725 / 49.6 | element 9, asphere |
| 17 | -40.329 | 1.1 | 1.84666 / 23.8 | element 10 |
| 18 | -61.665 | 16.898 | air |  |
| 19 | -723.265 | 4.425 | 1.84666 / 23.8 | element 11 |
| 20 | -61.965 | 1.6 | 1.48749 / 70.3 | element 12 |
| 21 | 82.427 | 7.649 | air | asphere |
| 22 | -40.118 | 1.6 | 1.834 / 37.2 | element 13 |
| 23 | -116.183 | 9.10779 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | -4.01821E-06 | 3.20252E-10 | -3.12345E-12 | 3.14559E-15 |
| 21 | 0 | -2.97715E-06 | -3.92189E-09 | 1.7948E-12 | -9.46067E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 87.5 | mm | 0.35 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 9.105 | mm | 0.0438 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.6 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
