# Zoom lens, 9 elements, 4.658 to 34.934 mm, f/3.4 to 6.1

- lens: US8014079B2/table-11
- source: US8014079B2
- example: Table 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.658 to 34.934
- f_number: 3.4 to 6.1
- half_field_deg: 41.3 to 6.31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 9 elements and 6 aspheric surfaces. The focal length is 4.658 to 34.934 mm at f/3.4 to 6.1,
with a half field of 41.3 to 6.31 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.658 | 3.39823 | 41.299 | 0.33 | 11.419 | 4.7279 | 4.0539 | 0.516017 |
| 2 | 12.7581 | 5.03777 | 16.782 | 5.6409 | 4.845 | 11.9031 | 3.8518 | 0.561773 |
| 3 | 34.9342 | 6.09979 | 6.3118 | 13 | 0.89 | 16.5706 | 3.6294 | 0.60129 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.8069 | 0.65 | 1.84666 / 23.8 | element 1 |
| 2 | 12.0234 | 2.8972 | 1.68863 / 52.8 | element 2 |
| 3 | -490.5877 | d3 | air | asphere |
| 4 | -568.8898 | 0.3 | 1.8047 / 41 | element 3 |
| 5 | 4.5767 | 2.7224 | air | asphere |
| 6 | -14.0098 | 0.3 | 1.816 / 46.6 | element 4 |
| 7 | 57.2828 | 0.2358 | air |  |
| 8 | 14.1631 | 0.9594 | 1.94595 / 18 | element 5 |
| 9 | -238.7693 | d9 | air |  |
| 10 | infinity | 0.3 | air | stop |
| 11 | 4.5405 | 2.5087 | 1.51845 / 70 | element 6, asphere |
| 12 | -12.4241 | 0.0964 | air | asphere |
| 13 | 5.2588 | 0.7915 | 1.6172 / 54.1 | element 7 |
| 14 | 7.9135 | 0.4 | 1.84666 / 23.8 | element 8 |
| 15 | 3.4514 | d15 | air |  |
| 16 | 19.391 | 1.4405 | 1.51845 / 70 | element 9, asphere |
| 17 | -25.1469 | d17 | air | asphere |
| 18 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | -1.66197E-06 | 1.18447E-06 | -5.02553E-08 | 1.07772E-09 | -1.09341E-11 | 3.78052E-14 |
| 5 | 0 | -4.176E-04 | -2.66984E-05 | 6.86983E-06 | -1.12718E-06 | 7.40629E-08 | -2.01494E-09 |
| 11 | 0 | -8.97952E-04 | 3.92079E-05 | -1.95984E-05 | 5.00932E-06 | -1.50902E-08 | -6.09931E-08 |
| 12 | 0 | 1.25409E-03 | 1.63953E-04 | -6.6971E-05 | 1.81836E-05 | -1.60412E-06 | 1.17236E-08 |
| 16 | 0 | 3.11792E-04 | -3.13905E-05 | 3.12763E-06 | -8.84964E-08 | 0 | 0 |
| 17 | 0 | 4.61277E-04 | -5.47272E-05 | 4.1027E-06 | -1.06668E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.658 | mm | 0.0186 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.51608 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.299 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 12.7581 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.56196 | mm | 0.00638 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 34.9342 | mm | 0.14 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.60174 | mm | 0.0175 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
