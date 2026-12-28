# Camera lens, 12 elements, 83.42 mm, f/1.46

- lens: US11402608B2/table-19
- source: US11402608B2
- example: Table 19, TABLE-US-00019 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 83.42
- f_number: 1.46
- half_field_deg: 14.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging lens system". It has 12 elements and 2
aspheric surfaces. The focal length is 83.42 mm at f/1.46, with a half field of 14.5 degrees.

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
| 1 | 2771.91 | 3 | 1.6134 / 44.3 | element 1 |
| 2 | 77.55 | 1.06 | air |  |
| 3 | 71.072 | 11.59 | 1.43875 / 95 | element 2 |
| 4 | 233.833 | 1.7 | air |  |
| 5 | 169.341 | 5.96 | 1.83481 / 42.7 | element 3 |
| 6 | 504.067 | 1.56 | air |  |
| 7 | 75.757 | 7.72 | 1.43875 / 95 | element 4 |
| 8 | 208.698 | 21.29 | air |  |
| 9 | 45.357 | 7.07 | 1.883 / 40.8 | element 5 |
| 10 | 91.22 | 1.57 | air |  |
| 11 | 36.235 | 9.13 | 1.43875 / 95 | element 6 |
| 12 | 182.643 | 0.8 | air |  |
| 13 | 189.667 | 2.5 | 1.673 / 38.3 | element 7 |
| 14 | 22.507 | 8.89 | air |  |
| 15 | infinity | 4.9 | air | stop |
| 16 | -40.735 | 1.3 | 1.673 / 38.3 | element 8 |
| 17 | 27.931 | 11.61 | 1.90043 / 37.4 | element 9 |
| 18 | -67.789 | 1.3 | air |  |
| 19 | -47.419 | 1.3 | 1.738 / 32.3 | element 10 |
| 20 | 32.679 | 8.18 | 1.83481 / 42.7 | element 11 |
| 21 | -66.97 | 0.25 | air |  |
| 22 | 190.114 | 3.25 | 1.7725 / 49.5 | element 12, asphere |
| 23 | -202.19 | 37.97 | air | asphere |
| 24 | infinity | 2 | 1.51633 / 64.1 |  |
| 25 | infinity | 0.503858 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 22 | 0 | -2.51E-06 | -1.181E-08 | 1.073E-12 | -2.199E-14 | -2.692E-17 |
| 23 | 0 | 2.395E-07 | -1.141E-08 | 9.221E-12 | -3.61E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 83.42 | mm | 0.334 | printed | TABLE-US-00019 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.5 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
