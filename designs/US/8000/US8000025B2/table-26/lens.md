# Zoom lens, 11 elements, 4.605 to 52.497 mm, f/3.42 to 5.64

- lens: US8000025B2/table-26
- source: US8000025B2
- example: Table 26, TABLE-US-00026 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.605 to 52.497
- f_number: 3.42 to 5.64
- half_field_deg: 40.9 to 4.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 11 elements and 3 aspheric surfaces. The focal length is 4.605 to 52.497 mm at f/3.42 to
5.64, with a half field of 40.9 to 4.22 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.6049 | 3.42225 | 40.901 | 0.3 | 18.1817 | 5.7814 | 2.5 | 0.932147 |
| 2 | 14.9993 | 4.69287 | 14.5275 | 9.7009 | 6.0382 | 4.2306 | 9.0943 | 0.898624 |
| 3 | 52.4971 | 5.64395 | 4.2181 | 21.5121 | 1 | 12.6513 | 5.2933 | 0.900697 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.7446 | 0.75 | 1.80518 / 25.5 | element 1 |
| 2 | 14.4253 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 14.4253 | 4.5806 | 1.58842 / 61.4 | element 3 |
| 4 | infinity | d4 | air | asphere |
| 5 | 51.4568 | 0.4 | 1.90366 / 31.3 | element 4 |
| 6 | 5.5627 | 3.1272 | air |  |
| 7 | -25.0776 | 0.4 | 1.72916 / 54.7 | element 5 |
| 8 | 14.2715 | 0.1666 | air |  |
| 9 | 10.681 | 1.5534 | 1.94595 / 18 | element 6 |
| 10 | 75.9334 | d10 | air |  |
| 11 | infinity | 0.3 | air | stop |
| 12 | 4.018 | 2.4433 | 1.48749 / 70.4 | element 7 |
| 13 | -21.0943 | 0.2 | air |  |
| 14 | 6.142 | 1.2353 | 1.68398 / 31.2 | element 8, asphere |
| 15 | -42.7056 | 0.01 | 1.56732 / 42.8 | element 9 |
| 16 | -42.7056 | 0.4 | 2.00069 / 25.5 | element 10 |
| 17 | 4.558 | d17 | air |  |
| 18 | 10.1212 | 1.3166 | 1.525 / 70.3 | element 11, asphere |
| 19 | 21.5183 | d19 | air |  |
| 20 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 6.17753E-06 | -1.49369E-09 | -8.29862E-11 | 4.82705E-13 | 0 |
| 14 | -2.06747 | -1.16941E-03 | -2.34186E-04 | -6.87246E-08 | -2.18647E-06 | 0 |
| 18 | 0 | -3.08123E-04 | 6.64049E-05 | -9.04968E-06 | 6.32666E-07 | -1.69826E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6049 | mm | 0.0184 | printed | TABLE-US-00026 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.93231 | mm | 0.006 | printed | TABLE-US-00026 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.901 deg, position 1 | 3.51 | mm | 0.0702 | printed | TABLE-US-00026 or the text next to it |
| f_2 | focal length | position 2 | 14.9993 | mm | 0.06 | printed | TABLE-US-00026 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.89902 | mm | 0.0075 | printed | TABLE-US-00026 or the text next to it |
| f_3 | focal length | position 3 | 52.4971 | mm | 0.21 | printed | TABLE-US-00026 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.90205 | mm | 0.0262 | printed | TABLE-US-00026 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
