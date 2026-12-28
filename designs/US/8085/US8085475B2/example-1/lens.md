# Zoom lens, 16 elements, 7.201 to 13.623 mm, f/4 to 4.09

- lens: US8085475B2/example-1
- source: US8085475B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.201 to 13.623
- f_number: 4 to 4.09
- half_field_deg: 59.02 to 38.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 16 elements and 2 aspheric surfaces. The focal length is 7.201
to 13.623 mm at f/4 to 4.09, with a half field of 59.02 to 38.14 degrees. The table gives 3
positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d14 | d24 | d26 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.2006 | 4.00268 | 59.0156 | 19.2075 | 1.9913 | 2.5261 | 5.1612 | 15.382795 |
| 2 | 9.9053 | 3.8538 | 48.702 | 9.1749 | 2.0522 | 2.01 | 10.965 | 15.388074 |
| 3 | 13.6229 | 4.09472 | 38.141 | 1.9157 | 1.299 | 1.85 | 18.0524 | 15.398247 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.6161 | 2 | 1.8042 / 46.5 | element 1 |
| 2 | 20.0318 | 6.2589 | air |  |
| 3 | 28.6219 | 1.8 | 1.8042 / 46.5 | element 2 |
| 4 | 16.57 | 2.6412 | air |  |
| 5 | 20.5213 | 1.7 | 1.808 / 40.9 | element 3 |
| 6 | 11.4706 | 7.7813 | air | asphere |
| 7 | -302.2546 | 1.05 | 1.497 / 81.6 | element 4 |
| 8 | 17.8882 | 0.26 | air |  |
| 9 | 18.0947 | 4.0084 | 1.8061 / 33.3 | element 5 |
| 10 | 60.7962 | d10 | air |  |
| 11 | 19.248 | 0.7 | 1.7433 / 49.2 | element 6 |
| 12 | 6.7714 | 2.2491 | 1.6727 / 32.2 | element 7 |
| 13 | 170.5112 | 1.8914 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 3979.6595 | 0.7 | 1.84666 / 23.8 | element 8 |
| 16 | 13.7826 | 2.3395 | 1.5168 / 64.2 | element 9 |
| 17 | -21.5482 | 1.319 | air |  |
| 18 | -9.5357 | 0.8 | 1.5168 / 64.2 | element 10 |
| 19 | 21.1996 | 2.8915 | 1.497 / 81.6 | element 11 |
| 20 | -15.0247 | 0.2 | air |  |
| 21 | -58.8651 | 1.9718 | 1.497 / 81.6 | element 12 |
| 22 | -20.7231 | 0.2 | air |  |
| 23 | 41.6674 | 3.2343 | 1.497 / 81.6 | element 13 |
| 24 | -20.805 | d24 | air |  |
| 25 | 26.6563 | 0.8 | 1.51823 / 59 | element 14 |
| 26 | 17.5364 | d26 | air |  |
| 27 | 84.0809 | 0.9 | 1.80518 / 25.5 | element 15 |
| 28 | 27.4443 | 3.5772 | 1.523 / 70.1 | element 16 |
| 29 | -39.9934 | d29 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -0.401413 | -2.82803E-05 | -1.13654E-07 | -7.54243E-10 | 5.36525E-12 | -3.87978E-14 |
| 29 | 0 | 5.16711E-05 | 2.64198E-07 | -6.34113E-09 | 9.00687E-11 | -4.31222E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.2006 | mm | 0.0288 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.38321 | mm | 0.0615 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 59.0156 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 9.9053 | mm | 0.0396 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.3886 | mm | 0.0616 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 13.6229 | mm | 0.0545 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 15.39895 | mm | 0.0616 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
