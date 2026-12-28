# Wide-angle lens, 11 elements, 3.85 mm, f/4.1

- lens: US12742945B2/example-3
- source: US12742945B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.85
- f_number: 4.1
- half_field_deg: 104.18
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Stereoscopic optical system and image
pickup apparatus". It has 11 elements and one aspheric surface. The focal length is 3.85 mm at
f/4.1, with a half field of 104.18 degrees.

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
- Half field: 104.18 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.681 | 1.4 | 2.001 / 29.1 | element 1 |
| 2 | 12.236 | 11.23 | air |  |
| 3 | 54.814 | 0.76 | 1.854 / 40.4 | element 2 |
| 4 | 9.538 | 4.71 | air | asphere |
| 5 | 91.244 | 0.76 | 1.883 / 40.8 | element 3 |
| 6 | 8.241 | 5.63 | 1.85478 / 24.8 | element 4 |
| 7 | 36.217 | 7.12 | air |  |
| 8 | infinity | 14.41 | 1.51633 / 64.1 |  |
| 9 | infinity | 1.9 | air |  |
| 10 | 28.26 | 0.78 | 1.91082 / 35.3 | element 5 |
| 11 | 11.944 | 2.8 | 1.5927 / 35.3 | element 6 |
| 12 | -26.153 | 0.7 | air |  |
| 13 | infinity | 1.21 | air | stop |
| 14 | infinity | 14.41 | 1.95375 / 32.3 |  |
| 15 | infinity | 1.51 | air |  |
| 16 | 16.501 | 0.68 | 1.90043 / 37.4 | element 7 |
| 17 | 12.163 | 2.2 | 1.43875 / 94.7 | element 8 |
| 18 | -58.748 | 1.76 | air |  |
| 19 | 21.262 | 3.26 | 1.43875 / 94.7 | element 9 |
| 20 | -14.448 | 0.3 | air |  |
| 21 | -50.926 | 3.13 | 1.497 / 81.5 | element 10 |
| 22 | -10.135 | 0.6 | 1.95375 / 32.3 | element 11 |
| 23 | -59.88 | 6.03 | air |  |
| 24 | infinity | 11.46 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0.078813 | -3.1982E-05 | 6.69832E-07 | -4.82627E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.85 | mm | 0.0154 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 11.46 | mm | 0.0458 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
