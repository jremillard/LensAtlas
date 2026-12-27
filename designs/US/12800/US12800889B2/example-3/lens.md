# Camera lens, 13 elements, 87.5 mm, f/1.86

- lens: US12800889B2/example-3
- source: US12800889B2
- example: Example 3, TABLE-US-00003 in text.md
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
| 1 | 56.682 | 6.478 | 1.84666 / 23.8 | element 1 |
| 2 | 318.773 | 0.2 | air |  |
| 3 | 50.234 | 8.612 | 1.59319 / 67.9 | element 2 |
| 4 | -271.667 | 1.2 | 1.854779 / 24.8 | element 3 |
| 5 | 37.409 | 4.817 | air |  |
| 6 | 44.054 | 6.278 | 1.49782 / 82.6 | element 4 |
| 7 | -2142.172 | 2.737 | air |  |
| 8 | -369.42 | 3.507 | 1.92286 / 20.9 | element 5 |
| 9 | -52.787 | 1.1 | 1.77047 / 29.7 | element 6 |
| 10 | 67.323 | 12.555 | air |  |
| 11 | infinity | 4.854 | air | stop |
| 12 | -34.128 | 1.1 | 1.72342 / 38 | element 7 |
| 13 | 306.831 | 0.2 | air |  |
| 14 | 92.9 | 6.152 | 1.83481 / 42.7 | element 8 |
| 15 | -56.452 | 4.41 | air |  |
| 16 | 875.397 | 9.115 | 1.69343 / 53.3 | element 9, asphere |
| 17 | -26.311 | 1.1 | 1.85026 / 32.4 | element 10 |
| 18 | -44.283 | 17.472 | air |  |
| 19 | -132.378 | 3.586 | 1.84666 / 23.8 | element 11 |
| 20 | -50.802 | 1.6 | 1.58887 / 61.1 | element 12 |
| 21 | -371.956 | 8.299 | air | asphere |
| 22 | -29.395 | 1.6 | 1.6935 / 53.2 | element 13 |
| 23 | -86.978 | 9.250677 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | -4.22271E-06 | -3.12823E-10 | -1.96537E-12 | 2.59367E-15 |
| 21 | 0 | -6.06022E-06 | -5.54411E-09 | -1.79582E-12 | -6.81506E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 87.5 | mm | 0.35 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 9.251 | mm | 0.0438 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.6 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
