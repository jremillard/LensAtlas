# Camera lens, 13 elements, 36.41 mm, f/1.45

- lens: US12386162B2/example-20
- source: US12386162B2
- example: Example 20, TABLE-US-00020 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.41
- f_number: 1.45
- half_field_deg: 30.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method of
manufacturing optical system". It has 13 elements and 3 aspheric surfaces. The focal length is 36.41
mm at f/1.45, with a half field of 30.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.5254 | 2 | 1.71736 / 29.6 | element 1 |
| 2 | 26.9952 | 8.652 | air |  |
| 3 | 42.97983 | 2.5 | 1.48749 / 70.3 | element 2 |
| 4 | 34.72137 | 5 | 1.94595 / 18 | element 3 |
| 5 | 45.1749 | 9.389 | air |  |
| 6 | -52.71945 | 6 | 1.603 / 65.4 | element 4 |
| 7 | -131.66451 | 0.2 | air |  |
| 8 | 55.12835 | 9 | 1.7725 / 49.6 | element 5, asphere |
| 9 | -66.63993 | 0.2 | air |  |
| 10 | 57.67591 | 13 | 1.59319 / 67.9 | element 6 |
| 11 | -28.99052 | 1.5 | 1.6727 / 32.2 | element 7 |
| 12 | 230.60272 | 5.399 | air |  |
| 13 | infinity | 13.354 | air | stop |
| 14 | -30.96994 | 1 | 1.6727 / 32.2 | element 8 |
| 15 | 1151.9058 | 2 | air |  |
| 16 | -406.76312 | 4 | 1.77377 / 47.2 | element 9, asphere |
| 17 | -45.06075 | 0.881 | air |  |
| 18 | 140.10078 | 6 | 1.59319 / 67.9 | element 10 |
| 19 | -58.07296 | 0.5 | air |  |
| 20 | -100 | 7 | 1.59319 / 67.9 | element 11 |
| 21 | -30.10496 | 0.5 | air |  |
| 22 | 74.17179 | 3 | 1.94595 / 18 | element 12 |
| 23 | 67.04188 | 7.824 | air |  |
| 24 | -26.97932 | 1.5 | 1.64769 / 33.7 | element 13, asphere |
| 25 | -290.34268 | 7 | air |  |
| 26 | infinity | 1.6 | 1.5168 / 63.9 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -6.93107E-07 | -4.54051E-10 | 1.72053E-12 | -1.39325E-15 |
| 16 | 0 | -1.46752E-05 | -1.19814E-08 | 3.20679E-11 | -2.43972E-13 |
| 24 | 0 | 1.09875E-05 | 2.56103E-09 | -8.6467E-12 | -3.14024E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.41 | mm | 0.146 | printed | TABLE-US-00020 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 9.6 | mm | 0.051 | printed | TABLE-US-00020 or the text next to it |
| ih | image height of the chief ray, magnitude | 30.7 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
