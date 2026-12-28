# Camera lens, 8 elements, 8.5 mm, f/1.9

- lens: US8970968B2/table-22
- source: US8970968B2
- example: Table 22, TABLE-US-00022 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.5
- f_number: 1.9
- half_field_deg: 30.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PENTAX Ricoh Imaging Company, Ltd. from the patent "Photographing lens system". It
has 8 elements and 3 aspheric surfaces. The focal length is 8.5 mm at f/1.9, with a half field of
30.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.952 | 0.8 | 1.6968 / 55.5 | element 1 |
| 2 | 6.34 | 2.841 | air |  |
| 3 | -17.785 | 0.8 | 1.59551 / 39.2 | element 2 |
| 4 | 10.006 | 5.45 | 1.883 / 40.8 | element 3 |
| 5 | -24.662 | 0.1 | air |  |
| 6 | 8.651 | 3.127 | 1.7725 / 49.6 | element 4 |
| 7 | -14.882 | 0.8 | 1.59551 / 39.2 | element 5 |
| 8 | 247.553 | 1.222 | air |  |
| 9 | infinity | 1.8 | air | stop |
| 10 | -9.067 | 0.936 | 1.76182 / 26.6 | element 6 |
| 11 | 5.614 | 3.526 | 1.75501 / 51.2 | element 7 |
| 12 | -54.579 | 1.39 | air | asphere |
| 13 | 14.11 | 2.126 | 1.8061 / 40.7 | element 8, asphere |
| 14 | -27.416 | 4.985 | air | asphere |
| 15 | infinity | 0.55 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.62 | air |  |
| 17 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.529094 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | 2.843E-04 | 2.922E-05 | -3.328E-07 |
| 13 | 0 | -3.866E-04 | 7.369E-06 | 8.788E-08 |
| 14 | 0 | -1.519E-04 | -5.426E-06 | 3.112E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.5 | mm | 0.051 | printed | TABLE-US-00022 or the text next to it |
| ih | image height of the chief ray, magnitude | 30.5 deg | 4.65 | mm | 0.093 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
