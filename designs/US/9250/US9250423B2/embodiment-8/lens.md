# Zoom lens, 12 elements, 45.399 to 143.998 mm, f/4.16 to 5.57

- lens: US9250423B2/embodiment-8
- source: US9250423B2
- example: Embodiment 8, TABLE-US-00030 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 45.399 to 143.998
- f_number: 4.16 to 5.57
- half_field_deg: 13.38 to 4.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, interchangeable lens apparatus and camera system". It has 12 elements and 2 aspheric
surfaces. The focal length is 45.399 to 143.998 mm at f/4.16 to 5.57, with a half field of 13.38 to
4.23 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 45.3992 | 4.16067 | 13.3764 | 3.307 | 17.4202 | 2.1961 | 7.8723 |
| 2 | 80.8535 | 5.27904 | 7.498 | 16.5223 | 6.6384 | 4.1723 | 16.6776 |
| 3 | 143.9979 | 5.56778 | 4.2336 | 41.4567 | 0.6691 | 1.6376 | 25.1815 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.2151 | 1.1 | 1.8061 / 33.3 | element 1 |
| 2 | 33.0874 | 4.2188 | 1.5168 / 64.2 | element 2 |
| 3 | -274.1124 | d3 | air |  |
| 4 | -157.0925 | 0.7 | 1.8061 / 33.3 | element 3 |
| 5 | 16.1698 | 2.3474 | 1.94595 / 18 | element 4 |
| 6 | 54.9349 | 1.2346 | air |  |
| 7 | -48.4477 | 0.7 | 1.72825 / 28.3 | element 5 |
| 8 | 84.7688 | d8 | air |  |
| 9 | 21.2411 | 3.1934 | 1.80998 / 40.9 | element 6 |
| 10 | -79.7586 | 0.2 | air | asphere |
| 11 | 14.2108 | 3.5322 | 1.72916 / 54.7 | element 7 |
| 12 | -144.6371 | 1.4461 | 2.001 / 29.1 | element 8 |
| 13 | 11.1176 | 3.7127 | air |  |
| 14 | infinity | 5.1284 | air | stop |
| 15 | 17.6632 | 2.659 | 1.5176 / 63.5 | element 9 |
| 16 | -71.0344 | d16 | air | asphere |
| 17 | 111.5662 | 0.6 | 1.834 / 37.3 | element 10 |
| 18 | 16.9211 | d18 | air |  |
| 19 | -40.638 | 0.7 | 1.48749 / 70.4 | element 11 |
| 20 | -386.7876 | 4.6949 | air |  |
| 21 | -127.1777 | 2.5019 | 1.84666 / 23.8 | element 12 |
| 22 | -29.5691 | 22.1976 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 1.24624E-05 | 5.52659E-08 | -1.3908E-09 | 9.50405E-12 |
| 16 | 0 | 2.68519E-05 | -7.20468E-07 | 2.71295E-08 | -3.6167E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 45.3992 | mm | 0.182 | printed | TABLE-US-00030 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.3764 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00030 or the text next to it |
| f_2 | focal length | position 2 | 80.8535 | mm | 0.323 | printed | TABLE-US-00030 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.498 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00030 or the text next to it |
| f_3 | focal length | position 3 | 143.9979 | mm | 0.576 | printed | TABLE-US-00030 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.2336 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
