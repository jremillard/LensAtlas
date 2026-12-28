# Camera lens, 13 elements, 36.52 mm, f/1.85

- lens: US12386162B2/example-13
- source: US12386162B2
- example: Example 13, TABLE-US-00013 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.52
- f_number: 1.85
- half_field_deg: 30.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method of
manufacturing optical system". It has 13 elements and 3 aspheric surfaces. The focal length is 36.52
mm at f/1.85, with a half field of 30.6 degrees.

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
- Half field: 30.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -344.23276 | 3 | 1.71736 / 29.6 | element 1 |
| 2 | 31.47663 | 8.864 | air |  |
| 3 | -5197.945 | 3 | 1.48749 / 70.3 | element 2 |
| 4 | 59.50193 | 4 | 1.94595 / 18 | element 3 |
| 5 | 141.00357 | 0.152 | air |  |
| 6 | 49.20783 | 7.5 | 1.603 / 65.4 | element 4 |
| 7 | -563.87665 | 4.981 | air |  |
| 8 | 39.1148 | 6 | 1.7725 / 49.6 | element 5, asphere |
| 9 | -139.68211 | 0.427 | air |  |
| 10 | 28.58681 | 8 | 1.59319 / 67.9 | element 6 |
| 11 | -50.0637 | 1.5 | 1.6727 / 32.2 | element 7 |
| 12 | 19.18437 | 5.399 | air |  |
| 13 | infinity | 6.346 | air | stop |
| 14 | infinity | 3 | air |  |
| 15 | -22.50724 | 1 | 1.6727 / 32.2 | element 8 |
| 16 | -81.31951 | 0.549 | air |  |
| 17 | -74.31824 | 3 | 1.77377 / 47.2 | element 9, asphere |
| 18 | -35.67165 | 0.203 | air |  |
| 19 | 180.93759 | 5 | 1.59319 / 67.9 | element 10 |
| 20 | -43.85092 | 0.5 | air |  |
| 21 | -132.62507 | 6 | 1.59319 / 67.9 | element 11 |
| 22 | -29.07561 | 0.549 | air |  |
| 23 | 317.64282 | 3 | 1.94595 / 18 | element 12 |
| 24 | 314.90339 | 6.932 | air |  |
| 25 | -26.84153 | 1.5 | 1.64769 / 33.7 | element 13, asphere |
| 26 | -77.55848 | 7 | air |  |
| 27 | infinity | 1.6 | 1.5168 / 64.1 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -1.59558E-06 | -1.6118E-09 | 2.67206E-12 | -4.02129E-15 |
| 17 | 0 | -1.62012E-05 | -2.42502E-08 | 1.25145E-10 | -1.02694E-12 |
| 25 | 0 | 7.25982E-06 | 1.79235E-08 | -4.70327E-11 | 2.68072E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.52 | mm | 0.146 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 9.6 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 30.6 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
