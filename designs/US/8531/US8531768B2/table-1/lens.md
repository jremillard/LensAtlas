# Zoom lens, 9 elements, 16.22 to 53.51 mm, f/3.6 to 5.8

- lens: US8531768B2/table-1
- source: US8531768B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.22 to 53.51
- f_number: 3.6 to 5.8
- half_field_deg: 47.1 to 15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system". It has 9 elements and 6 aspheric
surfaces. The focal length is 16.22 to 53.51 mm at f/3.6 to 5.8, with a half field of 47.1 to 15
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
| 1 | 16.22 | 3.6 | 47.1 | 24.748 | 6.268 | 7.703 | 4.18333 |
| 2 | 28.95 | 5.1 | 26.7 | 10.693 | 21.174 | 6.114 | 4.187381 |
| 3 | 53.51 | 5.8 | 15 | 3.022 | 47.468 | 1 | 4.196534 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 225.037 | 1.2 | 1.8042 / 46.5 | element 1 |
| 2 | 15.089 | 4.54 | air |  |
| 3 | 35.777 | 1.4 | 1.54358 / 55.7 | element 2, asphere |
| 4 | 25.707 | 0.1 | air | asphere |
| 5 | 23.83 | 2.897 | 1.84666 / 23.8 | element 3 |
| 6 | 56.89 | d6 | air |  |
| 7 | infinity | 0.2 | air | stop |
| 8 | 14.282 | 3.4 | 1.6935 / 53.2 | element 4, asphere |
| 9 | -36.678 | 0.1 | air | asphere |
| 10 | 23.448 | 3.4 | 1.618 / 63.4 | element 5 |
| 11 | -23.448 | 0.8 | 1.6727 / 32.2 | element 6 |
| 12 | 10.398 | 1.732 | air |  |
| 13 | -65.57 | 1.516 | 1.72916 / 54.7 | element 7 |
| 14 | -17.504 | 0.867 | air |  |
| 15 | -113.94 | 0.8 | 1.6968 / 55.5 | element 8 |
| 16 | 20.598 | d16 | air |  |
| 17 | 104.882 | 5.377 | 1.54358 / 55.7 | element 9, asphere |
| 18 | -38.373 | d18 | air | asphere |
| 19 | infinity | 2 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -6.506E-05 | 2.633E-07 | -6.673E-10 |
| 4 | 0 | -8.622E-05 | 3.361E-07 | -1.316E-09 |
| 8 | -1.654 | 2.252E-05 | 7.673E-08 | 0 |
| 9 | 0 | 5.473E-05 | -5.955E-08 | 0 |
| 17 | 0 | 1.953E-05 | -5.202E-08 | 7.721E-11 |
| 18 | 0 | 3.153E-05 | -1.037E-07 | 1.448E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.22 | mm | 0.0649 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.181 | mm | 0.0167 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 47.1 deg, position 1 | 14.2 | mm | 0.284 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 28.95 | mm | 0.116 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4.181 | mm | 0.0167 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.7 deg, position 2 | 14.2 | mm | 0.284 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 53.51 | mm | 0.214 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 4.181 | mm | 0.0268 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.0 deg, position 3 | 14.2 | mm | 0.284 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
