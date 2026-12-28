# Camera lens, 11 elements, 62.2 mm, f/2.94

- lens: US7777974B2/example-3
- source: US7777974B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 62.2
- f_number: 2.94
- half_field_deg: 19.35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Macro lens, optical apparatus, and method for
manufacturing the macro lens". It has 11 elements and one aspheric surface. The focal length is 62.2
mm at f/2.94, with a half field of 19.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.155 | 1.2 | 1.81554 / 44.35 | element 1 |
| 2 | 21.627 | 3.13 | air |  |
| 3 | 26.048 | 4.97 | 1.8044 / 39.57 | element 2 |
| 4 | -92.734 | 1.95 | air |  |
| 5 | 24.946 | 2.82 | 1.603 / 65.47 | element 3 |
| 6 | 76.3 | 1.29 | air |  |
| 7 | -105.025 | 1.2 | 1.64769 / 33.79 | element 4 |
| 8 | 21.392 | 2.96 | air |  |
| 9 | infinity | 2.38 | air | stop |
| 10 | -28.665 | 1.2 | 1.72825 / 28.46 | element 5 |
| 11 | 67.54 | 4.74 | 1.6779 / 50.7 | element 6 |
| 12 | -26.943 | 0.2 | air |  |
| 13 | 644.209 | 2.6 | 1.7859 / 44.18 | element 7 |
| 14 | -40.34 | 1.1 | air |  |
| 15 | -136.79 | 2.62 | 1.7552 / 27.51 | element 8 |
| 16 | -36.281 | 1.2 | 1.651 / 56.17 | element 9 |
| 17 | 29.881 | 11.92 | air | asphere |
| 18 | 49.534 | 8.38 | 1.63854 / 55.48 | element 10 |
| 19 | -40.027 | 1.2 | 1.75692 / 31.59 | element 11 |
| 20 | -133.204 | 38.487937 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0.0423 | -2.0662E-06 | -1.8298E-08 | 1.1E-10 | -2.6219E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 62.2 | mm | 0.249 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.5 | mm | 0.154 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 19.35 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
