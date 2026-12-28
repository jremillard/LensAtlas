# Zoom lens, 10 elements, 3.753 to 18.013 mm, f/3.5 to 5.9

- lens: US7567389B2/example-3
- source: US7567389B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.753 to 18.013
- f_number: 3.5 to 5.9
- half_field_deg: 38.63 to 8.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens, image pickup apparatus and
digital equipment". It has 10 elements and 8 aspheric surfaces. The focal length is 3.753 to 18.013
mm at f/3.5 to 5.9, with a half field of 38.63 to 8.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d7 | d10 | d16 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.753 | 3.5 | 38.631 | 6.8468 | 0.4 | 7.4468 | 2.9405 | 1.536 | 0.499689 |
| 2 | 8.256 | 4.654 | 18.46 | 3.9082 | 3.3385 | 4.5082 | 1.0569 | 6.3581 | 0.499946 |
| 3 | 18.013 | 5.9 | 8.801 | 0.4 | 6.8468 | 1 | 0.6097 | 10.3135 | 0.50014 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.054 | 0.7 | 1.8047 / 40.95 | element 1 |
| 2 | 6.339 | 2.5 | air | asphere |
| 3 | infinity | 7.9 | 1.90366 / 31.31 |  |
| 4 | infinity | d4 | air |  |
| 5 | 8.648 | 2.25 | 1.58913 / 61.24 | element 2, asphere |
| 6 | -8.99 | 0.4 | 1.84666 / 23.78 | element 3 |
| 7 | -11.441 | d7 | air |  |
| 8 | -11.953 | 0.4 | 1.757 / 47.73 | element 4 |
| 9 | 4.521 | 1.05 | 1.92286 / 20.88 | element 5 |
| 10 | 8.746 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 4.395 | 1.45 | 1.62263 / 58.19 | element 6, asphere |
| 13 | -14.674 | 0.52 | air | asphere |
| 14 | 11.051 | 0.4 | 1.84666 / 23.78 | element 7 |
| 15 | 2.504 | 1.65 | 1.6398 / 34.57 | element 8 |
| 16 | 10.529 | d16 | air |  |
| 17 | 12.788 | 0.7 | 1.53048 / 55.72 | element 9, asphere |
| 18 | 3.764 | d18 | air | asphere |
| 19 | -40.281 | 1.75 | 1.607 / 27.1 | element 10, asphere |
| 20 | -5.153 | 0.66 | air | asphere |
| 21 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -3.5267E-04 | -6.063E-06 | 1.5229E-07 | -7.8519E-09 |
| 5 | 0 | -3.8532E-04 | -5.7198E-06 | 4.0356E-07 | -1.8697E-08 |
| 12 | 0 | 5.589E-04 | 3.5832E-04 | -2.6362E-05 | 1.5011E-05 |
| 13 | 0 | 3.0385E-03 | 6.2078E-04 | -1.024E-04 | 3.6057E-05 |
| 17 | 0 | -4.0085E-05 | -1.0538E-03 | 5.6124E-04 | -6.623E-05 |
| 18 | 0 | -8.6847E-04 | -1.389E-03 | 6.4881E-04 | -7.5523E-05 |
| 19 | 0 | 9.7048E-04 | 3.9517E-04 | -3.4571E-05 | 5.2643E-07 |
| 20 | 0 | 4.2109E-03 | 4.7605E-04 | -5.4495E-05 | 1.1656E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.753 | mm | 0.015 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.4999 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.631 deg, position 1 | 2.848 | mm | 0.057 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 8.256 | mm | 0.033 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.4998 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.46 deg, position 2 | 2.848 | mm | 0.057 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 18.013 | mm | 0.0721 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.4996 | mm | 0.00901 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.801 deg, position 3 | 2.848 | mm | 0.057 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
