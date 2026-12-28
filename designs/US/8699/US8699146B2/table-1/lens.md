# Zoom lens, 8 elements, 4.68 to 46.76 mm, f/3.2 to 6

- lens: US8699146B2/table-1
- source: US8699146B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.68 to 46.76
- f_number: 3.2 to 6
- half_field_deg: 42.3 to 4.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system". It has 8 elements and 8 aspheric
surfaces. The focal length is 4.68 to 46.76 mm at f/3.2 to 6, with a half field of 42.3 to 4.8
degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d15 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.68 | 3.2 | 42.3 | 0.45 | 12.921 | 3.1 | 5.071 | 0.594709 |
| 2 | 16 | 4.6 | 13.6 | 12.008 | 3.482 | 4.607 | 9.84 | 0.59813 |
| 3 | 46.76 | 6 | 4.8 | 23.205 | 0.305 | 15.856 | 5.072 | 0.61525 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.944 | 0.9 | 1.84666 / 23.8 | element 1 |
| 2 | 16.417 | 0.32 | air |  |
| 3 | 17.549 | 2.847 | 1.618 / 63.4 | element 2 |
| 4 | -539.84 | d4 | air |  |
| 5 | 138.111 | 0.6 | 1.883 / 40.8 | element 3 |
| 6 | 5.256 | 1.94 | air |  |
| 7 | 67.086 | 0.5 | 1.59201 / 67 | element 4 |
| 8 | 6.616 | 0.05 | air |  |
| 9 | 6.144 | 2.299 | 1.6355 / 23.6 | element 5, asphere |
| 10 | 47.063 | d10 | air | asphere |
| 11 | infinity | 0.6 | air | stop |
| 12 | 4.296 | 2.5 | 1.497 / 81.6 | element 6, asphere |
| 13 | -9.307 | 0.1 | air | asphere |
| 14 | 9.15 | 1 | 1.60641 / 27.2 | element 7, asphere |
| 15 | 3.751 | d15 | air | asphere |
| 16 | 17 | 1.45 | 1.54358 / 55.7 | element 8, asphere |
| 17 | 77.613 | d17 | air | asphere |
| 18 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.56 | air |  |
| 20 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -2.522E-04 | -1.515E-05 | 7.945E-07 | -9.8E-08 |
| 10 | 0 | -5.491E-04 | 1.842E-05 | -2.464E-06 | 0 |
| 12 | -1 | -3.178E-04 | 9.672E-05 | -3.627E-05 | 0 |
| 13 | 0 | -1.225E-04 | -4.261E-04 | 1.945E-05 | 0 |
| 14 | 0 | 8.374E-05 | -9.096E-04 | 1.042E-04 | 0 |
| 15 | 0 | 1.321E-03 | -7.138E-04 | 1.304E-04 | 0 |
| 16 | 0 | -6.743E-05 | -8.734E-05 | 4.743E-06 | -9.597E-08 |
| 17 | 0 | -7.972E-05 | -9.46E-05 | 4.587E-06 | -8.287E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.68 | mm | 0.0187 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.3 deg, position 1 | 3.59 | mm | 0.0718 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.008 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.6 deg, position 2 | 3.98 | mm | 0.0796 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 46.76 | mm | 0.187 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0234 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.8 deg, position 3 | 3.98 | mm | 0.0796 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_2` (calculated 0.59813): printed fB 0.59, the table's paraxial focus is
  0.598.
- **Doubtful value** `bf_3` (calculated 0.61525): printed fB 0.59, the table's paraxial focus is
  0.615.
