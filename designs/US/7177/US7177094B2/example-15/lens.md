# Camera lens, 10 elements, 3.252 mm, f/2.71

- lens: US7177094B2/example-15
- source: US7177094B2
- example: Example 15, TABLE-US-00033 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.252
- f_number: 2.71
- half_field_deg: 32.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 10 elements and 3 aspheric surfaces. The focal length is 3.252 mm at f/2.71, with
a half field of 32.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.1048 | 0.7 | 1.8061 / 40.92 | element 1 |
| 2 | 5.9446 | 1.7 | air | asphere |
| 3 | infinity | 6.8 | 1.8061 / 40.92 |  |
| 4 | infinity | 0.25 | air |  |
| 5 | -15.8755 | 1.2 | 1.7725 / 49.6 | element 2 |
| 6 | -7.9342 | 0.2 | air |  |
| 7 | -5.4811 | 0.7 | 1.57099 / 50.8 | element 3 |
| 8 | 6.5 | 1.3 | 1.80518 / 25.42 | element 4 |
| 9 | 21.9926 | 9.7512 | air |  |
| 10 | infinity | 0 | air | stop |
| 11 | 3.8249 | 1.8 | 1.7432 / 49.34 | element 5, asphere |
| 12 | 8.7 | 0.7 | 1.84666 / 23.78 | element 6 |
| 13 | 3.5665 | 0.5 | air |  |
| 14 | 14.6834 | 1.3 | 1.72916 / 54.68 | element 7 |
| 15 | -14.3114 | 1.09986 | air |  |
| 16 | 7.2299 | 1.05 | 1.48749 / 70.23 | element 8 |
| 17 | 37.5176 | 2 | air |  |
| 18 | infinity | 2.6655 | air |  |
| 19 | -39.6012 | 0.7 | 1.84666 / 23.78 | element 9 |
| 20 | 10 | 1.2 | 1.7432 / 49.34 | element 10 |
| 21 | -17.1302 | 0.7 | air | asphere |
| 22 | infinity | 0.6 | 1.51633 / 64.14 |  |
| 23 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -2.5409E-04 | -1.8273E-05 | -3.9239E-07 |
| 11 | 0 | -1.0303E-03 | -2.5041E-05 | -5.4268E-06 |
| 21 | 0 | 7.1492E-04 | 3.4398E-04 | -3.5902E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.2525 | mm | 0.013 | printed | TABLE-US-00033 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.6 deg | 1.98 | mm | 0.0396 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height,
  thicknesses.
