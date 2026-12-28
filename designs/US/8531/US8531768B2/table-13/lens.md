# Zoom lens, 9 elements, 16.22 to 53.51 mm, f/3.6 to 5.8

- lens: US8531768B2/table-13
- source: US8531768B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.22 to 53.51
- f_number: 3.6 to 5.8
- half_field_deg: 46.7 to 15.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system". It has 9 elements and 6 aspheric
surfaces. The focal length is 16.22 to 53.51 mm at f/3.6 to 5.8, with a half field of 46.7 to 15.2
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
| 1 | 16.22 | 3.6 | 46.7 | 23.826 | 4.338 | 8.823 | 4.182354 |
| 2 | 30 | 5.2 | 25.7 | 9.882 | 21.63 | 6.135 | 4.186731 |
| 3 | 53.51 | 5.8 | 15.2 | 2.812 | 46.579 | 1 | 4.196243 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 441.134 | 1.2 | 1.8042 / 46.5 | element 1 |
| 2 | 15.334 | 4.334 | air |  |
| 3 | 36.506 | 1.4 | 1.54358 / 55.7 | element 2, asphere |
| 4 | 26.035 | 0.1 | air | asphere |
| 5 | 24.777 | 2.877 | 1.84666 / 23.8 | element 3 |
| 6 | 66.693 | d6 | air |  |
| 7 | infinity | 0.2 | air | stop |
| 8 | 13.665 | 3.378 | 1.6935 / 53.2 | element 4, asphere |
| 9 | -34.783 | 0.1 | air | asphere |
| 10 | 24.201 | 2.662 | 1.618 / 63.4 | element 5 |
| 11 | -26.411 | 0.8 | 1.6727 / 32.2 | element 6 |
| 12 | 10.345 | 2.5 | air |  |
| 13 | -42.413 | 1.569 | 1.72916 / 54.7 | element 7 |
| 14 | -16.112 | 1.266 | air |  |
| 15 | -331.19 | 0.8 | 1.6968 / 55.5 | element 8 |
| 16 | 19.092 | d16 | air |  |
| 17 | 184.462 | 5.243 | 1.54358 / 55.7 | element 9, asphere |
| 18 | -33.706 | d18 | air | asphere |
| 19 | infinity | 2 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -8.166E-05 | 4.355E-07 | -1.322E-09 |
| 4 | 0 | -1.025E-04 | 4.827E-07 | -1.87E-09 |
| 8 | -2.446 | 7.078E-05 | -1.802E-07 | 0 |
| 9 | 0 | 7.306E-05 | -2.24E-07 | 0 |
| 17 | 0 | 5.793E-06 | -9.687E-10 | 1.855E-11 |
| 18 | 0 | 1.584E-05 | -4.002E-08 | 7.153E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.22 | mm | 0.0649 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.182 | mm | 0.0167 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.7 deg, position 1 | 14.2 | mm | 0.284 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4.182 | mm | 0.0167 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 25.7 deg, position 2 | 14.2 | mm | 0.284 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 53.51 | mm | 0.214 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 4.182 | mm | 0.0268 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.2 deg, position 3 | 14.2 | mm | 0.284 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
