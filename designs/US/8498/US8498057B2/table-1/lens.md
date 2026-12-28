# Zoom lens, 6 elements, 4.7 to 22.7 mm, f/3.2 to 6.6

- lens: US8498057B2/table-1
- source: US8498057B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.7 to 22.7
- f_number: 3.2 to 6.6
- half_field_deg: 42.5 to 10.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system and electronic imaging apparatus".
It has 6 elements and 6 aspheric surfaces. The focal length is 4.7 to 22.7 mm at f/3.2 to 6.6, with
a half field of 42.5 to 10.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.7 | 3.2 | 42.5 | 16.683 | 2.88 | 3.631 | 0.588173 |
| 2 | 10.3 | 4.9 | 21.9 | 5.948 | 10.19 | 2.574 | 0.583846 |
| 3 | 22.7 | 6.6 | 10.2 | 0.468 | 22.84 | 1.8 | 0.572112 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -129.549 | 0.7 | 1.72916 / 54.7 | element 1 |
| 2 | 6.809 | 1.699 | air |  |
| 3 | 13.132 | 2.021 | 1.6355 / 23.9 | element 2, asphere |
| 4 | 44.831 | d4 | air | asphere |
| 5 | infinity | 0.55 | air | stop |
| 6 | 5.854 | 2.43 | 1.883 / 40.8 | element 3 |
| 7 | -13.731 | 0.6 | 1.92286 / 20.9 | element 4 |
| 8 | 38.64 | 0.1 | air |  |
| 9 | 6.76 | 1 | 1.60641 / 27.2 | element 5, asphere |
| 10 | 3.7 | d10 | air | asphere |
| 11 | 94.241 | 1.799 | 1.54358 / 55.7 | element 6, asphere |
| 12 | -10.707 | d12 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.56 | air |  |
| 15 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -7.595E-05 | -3.901E-06 | 3.832E-07 | -6.623E-09 |
| 4 | 0 | -3.23E-04 | -8.712E-06 | 5.671E-07 | -1.337E-08 |
| 9 | 0 | -1.422E-03 | 9.709E-05 | -4.081E-05 | 2.999E-06 |
| 10 | 0 | -1.198E-04 | 4.058E-04 | -1.218E-04 | 1.145E-05 |
| 11 | 0 | 5.009E-04 | -6.443E-05 | 4.986E-06 | -1.21E-07 |
| 12 | 0 | 1.104E-03 | -1.069E-04 | 7.053E-06 | -1.577E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.5 deg, position 1 | 3.59 | mm | 0.0718 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 10.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.9 deg, position 2 | 4.08 | mm | 0.0816 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 22.7 | mm | 0.0908 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0114 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.2 deg, position 3 | 4.08 | mm | 0.0816 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `bf_2` (calculated 0.583846): fB is printed as a constant 0.59, the paraxial
  focus of the printed table is 0.5838.
- **Doubtful value** `bf_3` (calculated 0.572112): fB is printed as a constant 0.59, the paraxial
  focus of the printed table is 0.5721.
