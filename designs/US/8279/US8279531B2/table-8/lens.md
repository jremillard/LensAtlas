# Zoom lens, 9 elements, 4.35 to 17.617 mm, f/3.42 to 6.1

- lens: US8279531B2/table-8
- source: US8279531B2
- example: Table 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.35 to 17.617
- f_number: 3.42 to 6.1
- half_field_deg: 42.95 to 11.32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 9 elements and 6 aspheric surfaces. The focal length is 4.35 to 17.617 mm at f/3.42 to 6.1,
with a half field of 42.95 to 11.32 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d17 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 4.35 | 3.42015 | 42.9474 | 17.7546 | 3.8 | 2.6 | 0.396382 |
| 2 | 7.4474 | 4.79568 | 26.2633 | 11.1758 | 3.7257 | 9.2531 | 0.340865 |
| 3 | 17.6174 | 6.09994 | 11.3236 | 0.9 | 8.9165 | 14.3381 | 0.399014 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1001.7976 | 0.7 | 1.8047 / 41 | element 1 |
| 2 | 9.2529 | 2.32 | air | asphere |
| 3 | infinity | 8.76 | 1.84666 / 23.8 |  |
| 4 | infinity | 2.7179 | air |  |
| 5 | -6.0897 | 0.4 | 1.72916 / 54.7 | element 2 |
| 6 | -18.9012 | 1.4001 | 1.84666 / 23.8 | element 3 |
| 7 | -9.0779 | d7 | air |  |
| 8 | infinity | -0.2 | air | stop |
| 9 | 6.773 | 3.1812 | 1.51443 / 63.3 | element 4, asphere |
| 10 | -39.1762 | 0.7489 | air |  |
| 11 | 25.3154 | 2.2768 | 1.497 / 81.6 | element 5 |
| 12 | -7.1445 | 0.4 | 1.8061 / 33.3 | element 6 |
| 13 | 24.666 | 0.3659 | air |  |
| 14 | 25.8972 | 2.1602 | 1.51443 / 63.3 | element 7, asphere |
| 15 | -10.2908 | d15 | air |  |
| 16 | -21.978 | 0.7 | 1.60602 / 57.4 | element 8, asphere |
| 17 | 11.5935 | d17 | air |  |
| 18 | 26.5807 | 2.5144 | 1.60602 / 57.4 | element 9, asphere |
| 19 | -12.5178 | 3 | air | asphere |
| 20 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -2.01792E-04 | -4.37333E-06 | 1.6638E-08 | -5.75782E-10 |
| 9 | -0.549906 | 1.2419E-04 | 1.47047E-06 | -9.51055E-09 | 6.33967E-09 |
| 14 | 0 | -8.48846E-04 | -2.27336E-06 | -5.96615E-07 | 0 |
| 16 | 0 | -1.72324E-04 | -2.8827E-05 | 1.58378E-06 | 0 |
| 18 | 0 | -4.38292E-05 | 1.49332E-05 | 1.80473E-07 | 0 |
| 19 | 0 | 1.67595E-04 | 2.25549E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.35 | mm | 0.0174 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.39644 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.9474 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 7.4474 | mm | 0.0298 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.34098 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 17.6174 | mm | 0.0705 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.39923 | mm | 0.00881 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
