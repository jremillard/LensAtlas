# Camera lens, 13 elements, 36.5 mm, f/1.85

- lens: US12386162B2/example-14
- source: US12386162B2
- example: Example 14, TABLE-US-00014 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.5
- f_number: 1.85
- half_field_deg: 30.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method of
manufacturing optical system". It has 13 elements and 4 aspheric surfaces. The focal length is 36.5
mm at f/1.85, with a half field of 30.7 degrees.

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
| 1 | -328.51209 | 3 | 1.71736 / 29.6 | element 1 |
| 2 | 30.62735 | 8.724 | air |  |
| 3 | 862.45645 | 3 | 1.48749 / 70.3 | element 2 |
| 4 | 57.42336 | 4 | 1.94595 / 18 | element 3 |
| 5 | 141.6317 | 0.1 | air |  |
| 6 | 44.98135 | 7.5 | 1.603 / 65.4 | element 4 |
| 7 | 5539.3174 | 5.241 | air |  |
| 8 | 41.3481 | 6 | 1.7725 / 49.6 | element 5, asphere |
| 9 | -119.73719 | 0.2 | air |  |
| 10 | 28.4748 | 8 | 1.59319 / 67.9 | element 6 |
| 11 | -45.24565 | 1.5 | 1.6727 / 32.2 | element 7 |
| 12 | 19.20206 | 5.399 | air |  |
| 13 | infinity | 6.366 | air | stop |
| 14 | infinity | 3 | air |  |
| 15 | -23.51305 | 1 | 1.6727 / 32.2 | element 8 |
| 16 | -129.15388 | 0.457 | air |  |
| 17 | -103.44705 | 3 | 1.77377 / 47.2 | element 9, asphere |
| 18 | -39.20704 | 0.417 | air | asphere |
| 19 | 131.40567 | 5 | 1.59319 / 67.9 | element 10 |
| 20 | -48.12075 | 0.5 | air |  |
| 21 | -100 | 6 | 1.59319 / 67.9 | element 11 |
| 22 | -26.83541 | 0.5 | air |  |
| 23 | 102.68371 | 3 | 1.94595 / 18 | element 12 |
| 24 | 106.30512 | 6.996 | air |  |
| 25 | -28.73049 | 1.5 | 1.64769 / 33.7 | element 13, asphere |
| 26 | -98.04242 | 7 | air |  |
| 27 | infinity | 1.6 | 1.5168 / 64.1 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -1.74572E-06 | -1.86902E-09 | 3.70243E-12 | -5.65794E-15 |
| 17 | 0 | -4.49752E-06 | -4.35264E-08 | 1.70129E-10 | -7.71012E-13 |
| 18 | 0 | 1.06552E-05 | 0 | 0 | 0 |
| 25 | 0 | 6.97711E-06 | 8.30426E-09 | -3.04728E-11 | -2.65514E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.5 | mm | 0.146 | printed | TABLE-US-00014 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 9.6 | mm | 0.051 | printed | TABLE-US-00014 or the text next to it |
| ih | image height of the chief ray, magnitude | 30.7 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
