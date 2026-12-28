# Zoom lens, 15 elements, 7.2 to 13.602 mm, f/4.05

- lens: US8085475B2/example-4
- source: US8085475B2
- example: Numerical Example 4, TABLE-US-00019 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.2 to 13.602
- f_number: 4.05
- half_field_deg: 59 to 37.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 15 elements and 3 aspheric surfaces. The focal length is 7.2 to
13.602 mm at f/4.05, with a half field of 59 to 37.62 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d13 | d21 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.2001 | 4.05005 | 58.9987 | 17.9459 | 2.1001 | 1.7 | 4.8308 | 15.372506 |
| 2 | 9.896 | 4.05027 | 48.482 | 8.0821 | 1.9877 | 2.0393 | 8.9439 | 15.845907 |
| 3 | 13.6017 | 4.05142 | 37.6168 | 1.5843 | 1.15 | 1.7 | 16.5218 | 15.850761 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.73 | 2 | 1.8042 / 46.5 | element 1 |
| 2 | 20.5 | 5.8599 | air |  |
| 3 | 26.7738 | 1.8 | 1.8042 / 46.5 | element 2 |
| 4 | 16.1 | 4.6431 | air |  |
| 5 | 19.6 | 1.55 | 1.8047 / 41 | element 3 |
| 6 | 10.6947 | 8.2691 | air | asphere |
| 7 | -298.8869 | 1.2645 | 1.497 / 81.6 | element 4 |
| 8 | 16.5741 | 5.6677 | 1.8061 / 33.3 | element 5 |
| 9 | 58.8412 | d9 | air |  |
| 10 | 19.4932 | 0.7 | 1.72342 / 38 | element 6 |
| 11 | 7.8055 | 4.1682 | 1.684 / 31.3 | element 7 |
| 12 | 65.511 | 1.506 | air | asphere |
| 13 | infinity | d13 | air | stop |
| 14 | 268.5429 | 0.7 | 1.84666 / 23.8 | element 8 |
| 15 | 18.6754 | 2.5199 | 1.51823 / 59 | element 9 |
| 16 | -12.4051 | 0.7879 | air |  |
| 17 | -9.4711 | 0.8 | 1.5168 / 64.2 | element 10 |
| 18 | 12.0042 | 3.7502 | 1.497 / 81.6 | element 11 |
| 19 | -17.2689 | 0.2 | air |  |
| 20 | 38.7677 | 2.9444 | 1.497 / 81.6 | element 12 |
| 21 | -18.3476 | d21 | air |  |
| 22 | 33.881 | 1 | 1.58144 / 40.9 | element 13 |
| 23 | 19.7967 | d23 | air |  |
| 24 | -205.2543 | 1 | 1.80518 / 25.5 | element 14 |
| 25 | 58.3121 | 3.355 | 1.525 / 70.3 | element 15 |
| 26 | -23.1748 | d26 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -0.441439 | -3.541E-05 | 1.15587E-07 | -3.7411E-09 | 2.31717E-11 | -9.50173E-14 |
| 12 | 0 | 4.91209E-05 | -2.40723E-06 | 1.65752E-07 | -4.61598E-09 | 0 |
| 26 | 0 | 7.10598E-05 | 6.08469E-08 | -1.63689E-09 | 4.66337E-11 | -2.92076E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.2001 | mm | 0.0288 | printed | TABLE-US-00019 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.37255 | mm | 0.0615 | printed | TABLE-US-00019 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 58.9987 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 9.896 | mm | 0.0396 | printed | TABLE-US-00019 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.84598 | mm | 0.0634 | printed | TABLE-US-00019 or the text next to it |
| f_3 | focal length | position 3 | 13.6017 | mm | 0.0544 | printed | TABLE-US-00019 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 15.85089 | mm | 0.0634 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
