# Zoom lens, 9 elements, 16.22 to 53.51 mm, f/2.9 to 5.7

- lens: US8531768B2/table-25
- source: US8531768B2
- example: Table 25, TABLE-US-00025 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.22 to 53.51
- f_number: 2.9 to 5.7
- half_field_deg: 47.1 to 15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system". It has 9 elements and 6 aspheric
surfaces. The focal length is 16.22 to 53.51 mm at f/2.9 to 5.7, with a half field of 47.1 to 15
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 16.22 | 2.9 | 47.1 | 23.448 | 7.235 | 6.5 | 3.186848 |
| 2 | 29.34 | 4.1 | 25.9 | 9.93 | 21.86 | 4.746 | 3.196551 |
| 3 | 53.51 | 5.7 | 15 | 2.514 | 45.775 | 1 | 3.208835 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 500 | 1.2 | 1.8042 / 46.5 | element 1 |
| 2 | 15.945 | 5.228 | air |  |
| 3 | 42.36 | 1.4 | 1.54358 / 55.7 | element 2, asphere |
| 4 | 27.963 | 0.105 | air | asphere |
| 5 | 30.983 | 2.617 | 1.84666 / 23.8 | element 3 |
| 6 | 98.717 | d6 | air |  |
| 7 | infinity | 0.2 | air | stop |
| 8 | 13.791 | 3.542 | 1.6935 / 53.2 | element 4, asphere |
| 9 | -36.511 | 0.1 | air | asphere |
| 10 | 27.027 | 3.18 | 1.618 / 63.4 | element 5 |
| 11 | -29.985 | 1.2 | 1.6727 / 32.2 | element 6 |
| 12 | 10.191 | 1.994 | air |  |
| 13 | -37.815 | 1.477 | 1.72916 / 54.7 | element 7 |
| 14 | -16.106 | 2.299 | air |  |
| 15 | -503.778 | 0.8 | 1.7725 / 49.6 | element 8 |
| 16 | 24.493 | d16 | air |  |
| 17 | 335.379 | 5.187 | 1.54358 / 55.7 | element 9, asphere |
| 18 | -28.721 | d18 | air | asphere |
| 19 | infinity | 2 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.206E-04 | 3.393E-07 | -7.784E-10 |
| 4 | 0 | -1.4E-04 | 4.05E-07 | -1.029E-09 |
| 8 | -1.042 | 2.58E-06 | 1.078E-07 | 0 |
| 9 | 0 | 6.311E-05 | -9.766E-08 | 0 |
| 17 | 0 | -2.043E-06 | 3.878E-08 | -1.706E-10 |
| 18 | 0 | 1.416E-05 | 1.754E-08 | -1.572E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.22 | mm | 0.0649 | printed | TABLE-US-00025 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.182 | mm | 0.0127 | printed | TABLE-US-00025 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 47.1 deg, position 1 | 14.2 | mm | 0.284 | printed | TABLE-US-00025 or the text next to it |
| f_2 | focal length | position 2 | 29.34 | mm | 0.117 | printed | TABLE-US-00025 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 3.182 | mm | 0.0147 | printed | TABLE-US-00025 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 25.9 deg, position 2 | 14.2 | mm | 0.284 | printed | TABLE-US-00025 or the text next to it |
| f_3 | focal length | position 3 | 53.51 | mm | 0.214 | printed | TABLE-US-00025 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 3.182 | mm | 0.0268 | printed | TABLE-US-00025 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.0 deg, position 3 | 14.2 | mm | 0.284 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_3` (calculated 3.20884): fB printed as constant 3.182; the paraxial focus
  of the printed table is 3.209.
