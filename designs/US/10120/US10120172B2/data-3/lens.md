# Camera lens, 10 elements, 48 mm, f/3.6

- lens: US10120172B2/data-3
- source: US10120172B2
- example: Numerical Data 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48
- f_number: 3.6
- half_field_deg: 15.89
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
including the same". It has 10 elements and 2 aspheric surfaces. The focal length is 48 mm at f/3.6,
with a half field of 15.89 degrees.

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
- Half field: 15.89 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.25 | 2.6 | 1.85478 / 24.8 | element 1 |
| 2 | 50.631 | 0.2 | air |  |
| 3 | 43.293 | 0.8 | 1.53775 / 74.7 | element 2 |
| 4 | 11.424 | 8.1 | air |  |
| 5 | -186.996 | 2.34 | 1.7725 / 49.6 | element 3 |
| 6 | -38.655 | 5.77 | air |  |
| 7 | -14.98 | 0.8 | 1.78472 / 25.7 | element 4 |
| 8 | 554.539 | 4.68 | 1.6968 / 55.5 | element 5 |
| 9 | -19.196 | 0.15 | air |  |
| 10 | 55.068 | 5 | 1.58313 / 59.4 | element 6, asphere |
| 11 | -18.319 | 0.5 | air | asphere |
| 12 | infinity | 1.84 | air | stop |
| 13 | -161.193 | 1.63 | 1.95906 / 17.5 | element 7 |
| 14 | -49.264 | 0.6 | 1.6134 / 44.3 | element 8 |
| 15 | 19.274 | 12 | air |  |
| 16 | infinity | 17.48 | air |  |
| 17 | -123.248 | 5.08 | 1.62299 / 58.2 | element 9 |
| 18 | -23.813 | 1.3 | 1.85478 / 24.8 | element 10 |
| 19 | -29.552 | 38.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -9.9772E-06 | 4.05621E-09 | 0 | 0 |
| 11 | 0 | 1.86618E-05 | 1.60228E-08 | 3.81452E-11 | 1.61469E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48 | mm | 0.192 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.53 | mm | 0.154 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 15.89 deg | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
