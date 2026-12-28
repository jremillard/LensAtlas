# Zoom lens, 16 elements, 7.205 to 13.617 mm, f/4 to 4.09

- lens: US8085475B2/example-2
- source: US8085475B2
- example: Numerical Example 2, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.205 to 13.617
- f_number: 4 to 4.09
- half_field_deg: 59.18 to 38.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 16 elements and 2 aspheric surfaces. The focal length is 7.205
to 13.617 mm at f/4 to 4.09, with a half field of 59.18 to 38.17 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d9 | d13 | d23 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.2052 | 4.00224 | 59.1763 | 19.1344 | 1.9956 | 2.5108 | 5.1707 | 15.386387 |
| 2 | 9.904 | 3.85285 | 48.7875 | 9.1208 | 2.0689 | 2.01 | 10.9634 | 15.389931 |
| 3 | 13.6166 | 4.0943 | 38.1653 | 1.8888 | 1.2998 | 1.85 | 18.0525 | 15.40279 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.4702 | 2 | 1.8042 / 46.5 | element 1 |
| 2 | 20.0318 | 6.2737 | air |  |
| 3 | 28.5986 | 1.8 | 1.8042 / 46.5 | element 2 |
| 4 | 16.57 | 2.7009 | air |  |
| 5 | 20.5213 | 1.7 | 1.808 / 40.9 | element 3 |
| 6 | 11.4455 | 8.0725 | air | asphere |
| 7 | -100.7502 | 1 | 1.497 / 81.6 | element 4 |
| 8 | 19.5801 | 4.0041 | 1.8061 / 33.3 | element 5 |
| 9 | 92.8867 | d9 | air |  |
| 10 | 18.8595 | 0.7 | 1.7433 / 49.2 | element 6 |
| 11 | 6.7434 | 2.2504 | 1.6727 / 32.2 | element 7 |
| 12 | 116.2534 | 1.8956 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 595.9506 | 0.7 | 1.84666 / 23.8 | element 8 |
| 15 | 13.8268 | 2.3462 | 1.5168 / 64.2 | element 9 |
| 16 | -21.1265 | 1.3208 | air |  |
| 17 | -9.7039 | 0.8 | 1.5168 / 64.2 | element 10 |
| 18 | 20.9908 | 2.8726 | 1.497 / 81.6 | element 11 |
| 19 | -15.7188 | 0.2 | air |  |
| 20 | -58.6471 | 1.9785 | 1.497 / 81.6 | element 12 |
| 21 | -20.6227 | 0.2 | air |  |
| 22 | 41.4694 | 3.238 | 1.497 / 81.6 | element 13 |
| 23 | -20.8236 | d23 | air |  |
| 24 | 26.6475 | 0.8 | 1.51823 / 59 | element 14 |
| 25 | 17.5329 | d25 | air |  |
| 26 | 81.8202 | 0.9 | 1.80518 / 25.5 | element 15 |
| 27 | 27.2707 | 3.5813 | 1.523 / 70.1 | element 16 |
| 28 | -40.3793 | d28 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -0.393507 | -2.91092E-05 | -9.83771E-08 | -1.09494E-09 | 7.8971E-12 | -4.73408E-14 |
| 28 | 0 | 5.27176E-05 | 2.51049E-07 | -5.9752E-09 | 8.53715E-11 | -4.07934E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.2052 | mm | 0.0288 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.3868 | mm | 0.0615 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 59.1763 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 9.904 | mm | 0.0396 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.39045 | mm | 0.0616 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 13.6166 | mm | 0.0545 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 15.40348 | mm | 0.0616 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
