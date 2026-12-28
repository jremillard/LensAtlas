# Camera lens, 11 elements, 83.33 mm, f/1.47

- lens: US11402608B2/table-22
- source: US11402608B2
- example: Table 22, TABLE-US-00022 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 83.33
- f_number: 1.47
- half_field_deg: 14.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging lens system". It has 11 elements and 2
aspheric surfaces. The focal length is 83.33 mm at f/1.47, with a half field of 14.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -139.88 | 3 | 1.6134 / 44.3 | element 1 |
| 2 | 112.158 | 1.58 | air |  |
| 3 | 116.552 | 7.98 | 1.43875 / 95 | element 2 |
| 4 | -8383.964 | 0.61 | air |  |
| 5 | 223.014 | 5.02 | 1.91082 / 35.2 | element 3 |
| 6 | 1115.178 | 0.5 | air |  |
| 7 | 97.484 | 10.53 | 1.43875 / 95 | element 4 |
| 8 | -278.224 | 24.35 | air |  |
| 9 | 50.692 | 8.37 | 1.8707 / 40.7 | element 5 |
| 10 | 111.676 | 0.3 | air |  |
| 11 | 35.422 | 11.49 | 1.43875 / 95 | element 6 |
| 12 | 218.664 | 1.1 | air |  |
| 13 | 255.875 | 2.21 | 1.673 / 38.3 | element 7 |
| 14 | 22.738 | 8.94 | air |  |
| 15 | infinity | 5.75 | air | stop |
| 16 | -37.151 | 1.3 | 1.64769 / 33.8 | element 8 |
| 17 | 29.471 | 13.1 | 1.8707 / 40.7 | element 9 |
| 18 | -48.561 | 2 | 1.5927 / 35.3 | element 10 |
| 19 | -141.966 | 0.25 | air |  |
| 20 | 272.103 | 3.91 | 1.7645 / 49.1 | element 11, asphere |
| 21 | -88.917 | 37.97 | air | asphere |
| 22 | infinity | 2 | 1.51633 / 64.1 |  |
| 23 | infinity | 0.518971 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 20 | 0 | -1.04E-06 | -4.528E-09 | 5.251E-13 | 7.851E-15 | -1.355E-17 |
| 21 | 0 | 1.38E-06 | -4.736E-09 | 6.78E-12 | 9.913E-16 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 83.33 | mm | 0.333 | printed | TABLE-US-00022 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.051 | printed | TABLE-US-00022 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.5 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
