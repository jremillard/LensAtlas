# Zoom lens, 8 elements, 5.145 to 24.24 mm, f/3.42 to 5.79

- lens: US8325424B2/table-8
- source: US8325424B2
- example: Table 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.145 to 24.24
- f_number: 3.42 to 5.79
- half_field_deg: 39.63 to 8.98
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 5 aspheric surfaces. The focal length is 5.145 to 24.24 mm at f/3.42 to 5.79,
with a half field of 39.63 to 8.98 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1452 | 3.42188 | 39.6255 | 0.5 | 13.7284 | 2.0537 | 5.5502 | 0.503184 |
| 2 | 11.1841 | 4.22392 | 18.5721 | 6.5774 | 5.1752 | 5.2917 | 6.1124 | 0.49016 |
| 3 | 24.24 | 5.78635 | 8.985 | 12.9775 | 1.45 | 13.8767 | 2.5363 | 0.486593 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.02146 | 0.8 | 1.84666 / 23.8 | element 1 |
| 2 | 22.94949 | 2.9 | 1.72916 / 54.7 | element 2 |
| 3 | -67.14728 | d3 | air | asphere |
| 4 | -29.93103 | 0.9 | 1.85976 / 40.6 | element 3, asphere |
| 5 | 5.46456 | 1.3633 | air | asphere |
| 6 | 7.77602 | 1.7 | 1.94595 / 18 | element 4 |
| 7 | 15.86423 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.80894 | 2.5 | 1.85976 / 40.6 | element 5, asphere |
| 10 | -17.74441 | 0.4 | 1.84666 / 23.8 | element 6 |
| 11 | 4.20335 | 0.6 | air |  |
| 12 | 31.08621 | 1.7 | 1.883 / 40.8 | element 7 |
| 13 | -13.05352 | d13 | air |  |
| 14 | -351.7021 | 1.8 | 1.58913 / 61.3 | element 8, asphere |
| 15 | -13.85677 | d15 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.282E-05 | 4.77959E-08 | -1.86769E-09 | 1.77279E-11 |
| 4 | 0 | 2.189E-04 | -2.69906E-06 | 1.7958E-08 | -8.75673E-11 |
| 5 | -3.91033 | 2.61805E-03 | -6.55634E-05 | 2.01069E-06 | -2.88747E-08 |
| 9 | -0.323663 | -2.30616E-04 | -5.24116E-06 | 7.79597E-07 | 2.49143E-07 |
| 14 | 0 | -3.12216E-05 | 2.03557E-05 | -1.20427E-06 | 2.708E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1452 | mm | 0.0206 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.50333 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.6255 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 11.1841 | mm | 0.0447 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.49039 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.5721 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 24.24 | mm | 0.097 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.48704 | mm | 0.0121 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.985 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
