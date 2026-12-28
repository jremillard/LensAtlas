# Zoom lens, 9 elements, 4.733 to 34.728 mm, f/3.21 to 6.09

- lens: US8014079B2/table-30
- source: US8014079B2
- example: Table 30, TABLE-US-00030 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.733 to 34.728
- f_number: 3.21 to 6.09
- half_field_deg: 40.69 to 6.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 9 elements and 6 aspheric surfaces. The focal length is 4.733 to 34.728 mm at f/3.21 to 6.09,
with a half field of 40.69 to 6.3 degrees. The table gives 3 positions.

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
| 1 | 4.7328 | 3.21434 | 40.686 | 0.33 | 10.5677 | 4.2303 | 4.4542 | 0.51302 |
| 2 | 12.8278 | 4.54698 | 16.5702 | 6.4862 | 4.6157 | 10.6474 | 4.3871 | 0.548727 |
| 3 | 34.7285 | 6.09156 | 6.3041 | 12.3667 | 0.89 | 17.9842 | 2.75 | 0.608886 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.1713 | 0.65 | 1.84666 / 23.8 | element 1 |
| 2 | 12.2277 | 2.9893 | 1.68863 / 52.8 | element 2 |
| 3 | -212.5029 | d3 | air | asphere |
| 4 | -355.7561 | 0.3 | 1.8047 / 41 | element 3 |
| 5 | 4.5431 | 2.6749 | air | asphere |
| 6 | -12.8317 | 0.3 | 1.816 / 46.6 | element 4 |
| 7 | 74.1805 | 0.2405 | air |  |
| 8 | 14.454 | 1.0126 | 1.94595 / 18 | element 5 |
| 9 | -110.0957 | d9 | air |  |
| 10 | infinity | 0.3 | air | stop |
| 11 | 4.5429 | 2.4643 | 1.51835 / 70.3 | element 6, asphere |
| 12 | -11.5578 | 0.1 | air | asphere |
| 13 | 5.4599 | 0.7651 | 1.618 / 63.4 | element 7 |
| 14 | 7.7538 | 0.4 | 1.84666 / 23.8 | element 8 |
| 15 | 3.4599 | d15 | air |  |
| 16 | 15.1998 | 1.5373 | 1.58332 / 59.1 | element 9, asphere |
| 17 | -45.541 | d17 | air | asphere |
| 18 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.21907E-05 | 3.74595E-07 | -3.21598E-08 | 1.2483E-09 | -2.30303E-11 | 1.61103E-13 |
| 5 | 0 | -3.95422E-04 | -6.72308E-05 | 1.49718E-05 | -1.83662E-06 | 1.03246E-07 | -2.43887E-09 |
| 11 | 0 | -1.20975E-03 | 6.77348E-05 | -3.25317E-05 | 4.71109E-06 | 2.09095E-07 | -6.47252E-08 |
| 12 | 0 | 8.41212E-04 | 2.10864E-04 | -7.78307E-05 | 1.33614E-05 | -3.80272E-07 | -6.17202E-08 |
| 16 | 0 | 1.10298E-03 | -8.78743E-05 | 3.90375E-06 | -9.32794E-08 | 0 | 0 |
| 17 | 0 | 1.40125E-03 | -1.15319E-04 | 4.35142E-06 | -9.14863E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7328 | mm | 0.0189 | printed | TABLE-US-00030 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.51311 | mm | 0.006 | printed | TABLE-US-00030 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.686 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00030 or the text next to it |
| f_2 | focal length | position 2 | 12.8278 | mm | 0.0513 | printed | TABLE-US-00030 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.54895 | mm | 0.00641 | printed | TABLE-US-00030 or the text next to it |
| f_3 | focal length | position 3 | 34.7285 | mm | 0.139 | printed | TABLE-US-00030 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.60946 | mm | 0.0174 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
