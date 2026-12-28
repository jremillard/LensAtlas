# Zoom lens, 8 elements, 5.147 to 24.248 mm, f/3.34 to 6.2

- lens: US8325424B2/table-11
- source: US8325424B2
- example: Table 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.147 to 24.248
- f_number: 3.34 to 6.2
- half_field_deg: 39.64 to 9.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 5 aspheric surfaces. The focal length is 5.147 to 24.248 mm at f/3.34 to 6.2,
with a half field of 39.64 to 9.02 degrees. The table gives 3 positions.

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
| 1 | 5.1466 | 3.33816 | 39.6377 | 0.5 | 14.5217 | 1.908 | 5.7131 | 0.511017 |
| 2 | 11.181 | 4.20129 | 18.5711 | 6.7559 | 5.5731 | 6.0145 | 5.8587 | 0.484349 |
| 3 | 24.2483 | 6.20279 | 9.0207 | 11.866 | 1.45 | 15.8554 | 2.4937 | 0.491775 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.48544 | 0.7 | 2.14422 / 17.5 | element 1 |
| 2 | 42.37542 | 2.5 | 1.883 / 40.8 | element 2 |
| 3 | -54.64303 | d3 | air | asphere |
| 4 | -24.97959 | 0.9 | 1.85976 / 40.6 | element 3, asphere |
| 5 | 5.4827 | 0.9678 | air | asphere |
| 6 | 7.81948 | 1.7 | 2.0017 / 20.6 | element 4 |
| 7 | 20.38775 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.85241 | 2.5 | 1.85976 / 40.6 | element 5, asphere |
| 10 | -19.04782 | 0.4 | 1.84666 / 23.8 | element 6 |
| 11 | 4.26231 | 0.6 | air |  |
| 12 | 37.18501 | 1.5 | 1.883 / 40.8 | element 7 |
| 13 | -13.6692 | d13 | air |  |
| 14 | -136.7389 | 1.8 | 1.8042 / 46.5 | element 8, asphere |
| 15 | -14.90167 | d15 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.47762E-05 | 5.09518E-08 | -1.9497E-09 | 1.59565E-11 |
| 4 | 0 | 2.31527E-04 | -2.90013E-06 | 1.68839E-08 | -5.66432E-11 |
| 5 | -3.52458 | 2.23158E-03 | -4.5331E-05 | 1.14427E-06 | -1.66385E-08 |
| 9 | -0.307449 | -2.4443E-04 | -4.77575E-06 | 7.41211E-07 | 2.49143E-07 |
| 14 | 0 | -6.50732E-05 | 1.3443E-05 | -7.09989E-07 | 1.38939E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1466 | mm | 0.0206 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.51113 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.6377 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 11.181 | mm | 0.0447 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.48442 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.5711 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 24.2483 | mm | 0.097 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.49197 | mm | 0.0121 | printed | TABLE-US-00011 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.0207 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
