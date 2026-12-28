# Camera lens, 10 elements, 28.805 mm, f/2.07

- lens: US12791842B2/example-3
- source: US12791842B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.805
- f_number: 2.07
- half_field_deg: 37.27
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 10 elements and 4 aspheric surfaces. The focal length is
28.805 mm at f/2.07, with a half field of 37.27 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.27 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.41078 | 1 | 1.48749 / 70.31 | element 1 |
| 2 | 16.22403 | 3.6 | air |  |
| 3 | -70.24185 | 1.3 | 1.82115 / 24.06 | element 2, asphere |
| 4 | 148.16663 | 0.2 | air | asphere |
| 5 | 20.51937 | 4 | 1.883 / 40.66 | element 3 |
| 6 | -32.92528 | 1.1 | 1.5927 / 35.27 | element 4 |
| 7 | 65.09547 | 2 | air |  |
| 8 | infinity | 4 | air | stop |
| 9 | 44.7511 | 3.3 | 2.001 / 29.12 | element 5 |
| 10 | -20.22294 | 0.8 | 1.7552 / 27.57 | element 6 |
| 11 | 61.74745 | 4.4 | air |  |
| 12 | -12.31509 | 0.9 | 1.84666 / 23.8 | element 7 |
| 13 | -49.27479 | 0.2 | air |  |
| 14 | -1190.5497 | 6.3 | 1.76802 / 49.23 | element 8 |
| 15 | -19.49783 | 3.5 | air | asphere |
| 16 | 76.50071 | 4.7 | 1.77377 / 47.18 | element 9 |
| 17 | -42.68869 | 4.6 | air | asphere |
| 18 | -34.74758 | 1.2 | 1.64769 / 33.73 | element 10 |
| 19 | 714.84773 | 10 | air |  |
| 20 | infinity | 1.6 | 1.5168 / 63.88 |  |
| 21 | infinity | 0.800082 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -3.81302E-05 | 1.79518E-07 | 0 | 0 |
| 4 | 0 | -2.3236E-05 | 2.17814E-07 | 2.83578E-10 | 0 |
| 15 | 0 | -3.48371E-06 | 1.39242E-08 | 1.83753E-10 | 2.97697E-13 |
| 17 | 0 | 2.81807E-05 | -1.57952E-08 | 4.54301E-11 | -1.20045E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.805 | mm | 0.115 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.8 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.27 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
