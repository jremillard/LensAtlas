# Zoom lens, 17 elements, 28.7 to 43.88 mm, f/4.6

- lens: US9915811B2/table-21
- source: US9915811B2
- example: Table 21, TABLE-US-00021 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.7 to 43.88
- f_number: 4.6
- half_field_deg: 45.3 to 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system having first, second,
and fourth lens groups which move during zooming". It has 17 elements and 2 aspheric surfaces. The
focal length is 28.7 to 43.88 mm at f/4.6, with a half field of 45.3 to 32.3 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d17 | d24 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 28.7 | 4.6 | 45.3 | 24.743 | 5.032 | 23.954 | 66.070151 |
| 2 | 35 | 4.6 | 38.9 | 14.965 | 9.756 | 15.895 | 74.130475 |
| 3 | 43.88 | 4.6 | 32.3 | 7.088 | 16.65 | 5.93 | 84.095257 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.64 | 2.05 | 1.7725 / 49.6 | element 1 |
| 2 | 27.201 | 0.2 | 1.52972 / 42.7 |  |
| 3 | 23.035 | 9.7 | air | asphere |
| 4 | 66.845 | 1.95 | 1.72916 / 54.7 | element 2 |
| 5 | 32.191 | 8.67 | air |  |
| 6 | -87.917 | 2.33 | 1.618 / 63.4 | element 3 |
| 7 | 46.539 | 5.24 | air |  |
| 8 | 53.814 | 8.95 | 1.6134 / 44.3 | element 4 |
| 9 | -122.685 | d9 | air |  |
| 10 | 56.394 | 3.48 | 1.58144 / 40.7 | element 5 |
| 11 | 177.94 | 2.36 | air |  |
| 12 | 140.867 | 1.5 | 1.8 / 29.9 | element 6 |
| 13 | 28.694 | 6.66 | 1.59551 / 39.2 | element 7 |
| 14 | -173.644 | 6.545 | air |  |
| 15 | 72.548 | 3.82 | 1.497 / 81.6 | element 8 |
| 16 | -116.078 | 1.57 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | -84.818 | 1.5 | 1.816 / 46.6 | element 9 |
| 19 | 35.711 | 4.6 | 1.65412 / 39.7 | element 10 |
| 20 | -67.461 | 0.96 | air |  |
| 21 | -159.881 | 1.5 | 1.834 / 37.2 | element 11 |
| 22 | 71.757 | 0.94 | air |  |
| 23 | 66.173 | 2.36 | 1.80518 / 25.4 | element 12 |
| 24 | 387.509 | d24 | air |  |
| 25 | 34.203 | 5.6 | 1.8061 / 40.9 | element 13 |
| 26 | infinity | 1.53 | 1.83481 / 42.7 | element 14 |
| 27 | 22.017 | 11.65 | 1.497 / 81.6 | element 15 |
| 28 | -55.216 | 1.21 | air |  |
| 29 | -3234.831 | 0.3 | 1.52972 / 42.7 | asphere |
| 30 | -3234.831 | 2.55 | 1.834 / 37.2 | element 16 |
| 31 | 34.948 | 7.35 | 1.48749 / 70.2 | element 17 |
| 32 | -100.886 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 2.965E-06 | -1.833E-10 | 9.625E-13 | -2.739E-15 |
| 29 | 0 | -3.186E-06 | 1.201E-09 | -2.848E-12 | 3.902E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | TABLE-US-00021 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 66.07 | mm | 0.264 | printed | TABLE-US-00021 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.3 deg, position 1 | 27.8 | mm | 0.556 | printed | TABLE-US-00021 or the text next to it |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | TABLE-US-00021 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 74.13 | mm | 0.297 | printed | TABLE-US-00021 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 38.9 deg, position 2 | 27.8 | mm | 0.556 | printed | TABLE-US-00021 or the text next to it |
| f_3 | focal length | position 3 | 43.88 | mm | 0.176 | printed | TABLE-US-00021 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 84.1 | mm | 0.336 | printed | TABLE-US-00021 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 32.3 deg, position 3 | 27.8 | mm | 0.556 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, which surfaces belong to an element.
- The thin layers (n 1.52972) at surfaces 2 and 29 are aspheric resin layers on glass, not separate
  lenses.
