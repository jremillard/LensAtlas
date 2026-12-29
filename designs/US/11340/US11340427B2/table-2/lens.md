# Camera lens, 7 elements, 15.488 mm, f/1.6

- lens: US11340427B2/table-2
- source: US11340427B2
- example: Table 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.488
- f_number: 1.6
- half_field_deg: 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by JIANGXI LIANCHUANG ELECTRONIC CO., LTD. from the patent "Optical lens system and
vehicle camera". It has 7 elements and 4 aspheric surfaces. The focal length is 15.488 mm at f/1.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.494478 | 2.371605 | 1.613 / 37.01 | element 1 |
| 2 | -63.149885 | 0.261495 | air |  |
| 3 | infinity | 1.802385 | air | stop in the patent, stop |
| 4 | 34.746436 | 4.103308 | 1.693 / 53.2 | 3 in the patent, element 2, asphere |
| 5 | -74.219015 | 0.285721 | air | 4 in the patent, asphere |
| 6 | 18.289763 | 7.07252 | 1.497 / 81.59 | 5 in the patent, element 3 |
| 7 | -18.289763 | 2.277053 | air | 6 in the patent |
| 8 | 18.581112 | 4.773657 | 1.593 / 67.33 | 7 in the patent, element 4 |
| 9 | -11.880198 | 0.751239 | 1.689 / 31.16 | 8 in the patent, element 5 |
| 10 | 11.880198 | 0.452731 | air | 9 in the patent |
| 11 | 12.035616 | 3.044081 | 1.911 / 35.26 | 10 in the patent, element 6 |
| 12 | 40.715315 | 1.599017 | air | 11 in the patent |
| 13 | -13.192815 | 0.802963 | 1.693 / 53.2 | 12 in the patent, element 7, asphere |
| 14 | 50.505483 | 1.5 | air | 13 in the patent, asphere |
| 15 | infinity | 0.4 | 1.517 / 64.2 | 14 in the patent |
| 16 | infinity | 2.027862 | air | 15 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -1.670138 | -8.022639E-05 | -4.302874E-07 | -1.08551E-08 | 7.123604E-11 | 0 |
| 5 | -8.862262 | -2.201658E-05 | -1.618435E-07 | -8.234636E-09 | 9.767447E-11 | 0 |
| 13 | -5.956645 | -8.492779E-04 | 5.495009E-05 | -3.232166E-06 | 1.033001E-07 | -1.285605E-09 |
| 14 | -16.121277 | -3.339555E-04 | 3.810517E-05 | -1.821911E-06 | 3.618848E-08 | -6.152127E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.488 | mm | 0.062 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
- Field: the plots of the patent are labelled up to this angle.
