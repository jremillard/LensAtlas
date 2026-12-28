# Zoom lens, 12 elements, 4.5 to 81 mm, f/3.6 to 6

- lens: US8675278B2/table-1
- source: US8675278B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 81
- f_number: 3.6 to 6
- half_field_deg: 44.2 to 2.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "High zoom-ratio zoom lens system". It has 12
elements and 7 aspheric surfaces. The focal length is 4.5 to 81 mm at f/3.6 to 6, with a half field
of 44.2 to 2.7 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d20 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.5 | 3.6 | 44.2 | 0.4 | 15.92 | 5.563 | 3.807 | 0.588048 |
| 2 | 19 | 5 | 11.5 | 15.124 | 5.014 | 8.308 | 10.171 | 0.584713 |
| 3 | 81 | 6 | 2.7 | 27.439 | 0.997 | 18.858 | 2.024 | 0.594261 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.605 | 0.9 | 2.001 / 29.1 | element 1 |
| 2 | 24.193 | 0.2 | air |  |
| 3 | 24.577 | 3.3 | 1.435 / 95 | element 2 |
| 4 | 1738.451 | 0.1 | air |  |
| 5 | 25.784 | 2.65 | 1.59282 / 68.6 | element 3 |
| 6 | 173.956 | d6 | air |  |
| 7 | 98.562 | 0.7 | 1.883 / 40.8 | element 4 |
| 8 | 5.65 | 2.6 | air |  |
| 9 | -18.251 | 0.7 | 1.72916 / 54.7 | element 5 |
| 10 | 7.819 | 0.1 | air |  |
| 11 | 7.231 | 1.92 | 1.82115 / 24.1 | element 6, asphere |
| 12 | -1000 | d12 | air | asphere |
| 13 | infinity | 0.6 | air | stop |
| 14 | 8.257 | 1.28 | 1.59201 / 67 | element 7, asphere |
| 15 | -33.929 | 0.1 | air | asphere |
| 16 | 6.125 | 1.6 | 1.48749 / 70.4 | element 8 |
| 17 | -12.378 | 0.65 | 1.90366 / 31.3 | element 9 |
| 18 | -26.434 | 0.1 | air |  |
| 19 | 10.27 | 0.6 | 1.91082 / 35.2 | element 10 |
| 20 | 4.195 | d20 | air |  |
| 21 | 12.255 | 2.46 | 1.54358 / 55.7 | element 11, asphere |
| 22 | -13.877 | 0.1 | air | asphere |
| 23 | -13.628 | 0.7 | 1.60641 / 27.2 | element 12, asphere |
| 24 | -145.412 | d24 | air |  |
| 25 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 26 | infinity | 0.56 | air |  |
| 27 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -7.322E-05 | -1.316E-05 | 7.02E-07 | -1.332E-08 |
| 12 | 0 | -4.612E-06 | -3.441E-06 | 3.197E-07 | 0 |
| 14 | -1 | -1.129E-04 | 6.733E-06 | 2.654E-07 | -1.777E-07 |
| 15 | 0 | 3.024E-05 | 1.825E-05 | -2.052E-06 | 0 |
| 21 | 0 | -1.686E-04 | 3.03E-05 | -2.347E-06 | 5.855E-08 |
| 22 | 0 | 2.038E-03 | -1.498E-04 | 1.536E-06 | 5.729E-08 |
| 23 | 0 | 1.995E-03 | -1.602E-04 | 3.426E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.2 deg, position 1 | 3.7 | mm | 0.074 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.0095 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.5 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 81 | mm | 0.324 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0405 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.7 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
