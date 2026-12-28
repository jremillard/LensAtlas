# Zoom lens, 17 elements, 7.224 to 13.585 mm, f/4.06 to 4.08

- lens: US8411368B2/example-7
- source: US8411368B2
- example: Numerical Example 7, TABLE-US-00037 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.224 to 13.585
- f_number: 4.06 to 4.08
- half_field_deg: 59.06 to 38.08
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 17 elements and 3 aspheric surfaces. The focal length is 7.224
to 13.585 mm at f/4.06 to 4.08, with a half field of 59.06 to 38.08 degrees. The table gives 3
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
| 1 | 7.2243 | 4.06339 | 59.0597 | 19.9455 | 2.67 | 3.0288 | 5.2884 | 15.305849 |
| 2 | 9.8927 | 3.88367 | 48.7147 | 9.937 | 2.48 | 2.3581 | 11.0458 | 15.313755 |
| 3 | 13.5855 | 4.08364 | 38.0758 | 2.6861 | 1.4 | 2.2278 | 17.7148 | 15.327661 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.9826 | 2 | 1.83481 / 42.7 | element 1 |
| 2 | 20.9107 | 0.1 | 1.51358 / 51.5 | element 2 |
| 3 | 20.1054 | 5.2477 | air | asphere |
| 4 | 28.165 | 1.8 | 1.8042 / 46.5 | element 3 |
| 5 | 17.4095 | 3.0175 | air |  |
| 6 | 22.9407 | 1.7 | 1.808 / 40.9 | element 4 |
| 7 | 12.3329 | 7.5841 | air | asphere |
| 8 | -76.201 | 0.9982 | 1.497 / 81.6 | element 5 |
| 9 | 20.0608 | 3.7903 | 1.8061 / 33.3 | element 6 |
| 10 | 92.4401 | d10 | air |  |
| 11 | 21.6448 | 0.6965 | 1.744 / 44.8 | element 7 |
| 12 | 6.3493 | 3.285 | 1.68893 / 31.2 | element 8 |
| 13 | 219.858 | 1.8403 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 193.1305 | 0.7 | 1.84666 / 23.8 | element 9 |
| 16 | 12.6821 | 2.6848 | 1.5168 / 64.2 | element 10 |
| 17 | -17.2771 | 0.971 | air |  |
| 18 | -9.7 | 0.8073 | 1.51742 / 52.1 | element 11 |
| 19 | infinity | 3.0391 | 1.51742 / 52.1 | element 12 |
| 20 | -18.2892 | 0.1995 | air |  |
| 21 | -43.0211 | 1.6964 | 1.497 / 81.6 | element 13 |
| 22 | -20.2508 | 0.2702 | air |  |
| 23 | 49.4067 | 3.1407 | 1.497 / 81.6 | element 14 |
| 24 | -18.1515 | d24 | air |  |
| 25 | 28.936 | 0.9604 | 1.51742 / 52.1 | element 15 |
| 26 | 18.5351 | d26 | air |  |
| 27 | -1362.7028 | 0.9009 | 1.80518 / 25.5 | element 16 |
| 28 | 42.3953 | 2.8207 | 1.523 / 70.1 | element 17 |
| 29 | -29.1731 | d29 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.235976 | 5.47891E-06 | -1.5017E-09 | -1.08127E-11 | 6.68891E-15 | -1.45786E-17 |
| 7 | -1.25675 | 2.76324E-05 | 6.29138E-08 | -1.42803E-11 | 2.94442E-13 | -2.03884E-15 |
| 29 | 0.0254186 | 6.83869E-05 | 8.18446E-08 | 7.76681E-10 | -1.11959E-12 | -7.22409E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.2243 | mm | 0.0289 | printed | TABLE-US-00037 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.3061 | mm | 0.0612 | printed | TABLE-US-00037 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 59.0597 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00037 or the text next to it |
| f_2 | focal length | position 2 | 9.8927 | mm | 0.0396 | printed | TABLE-US-00037 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.31409 | mm | 0.0613 | printed | TABLE-US-00037 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 48.7147 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00037 or the text next to it |
| f_3 | focal length | position 3 | 13.5855 | mm | 0.0543 | printed | TABLE-US-00037 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 15.32811 | mm | 0.0613 | printed | TABLE-US-00037 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 38.0758 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00037 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
