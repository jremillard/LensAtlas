# Zoom lens, 11 elements, 4.753 to 83.992 mm, f/2.92 to 5.12

- lens: US8064144B2/table-18
- source: US8064144B2
- example: Table 18, TABLE-US-00018 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.753 to 83.992
- f_number: 2.92 to 5.12
- half_field_deg: 38.56 to 2.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 11 elements and 3 aspheric surfaces. The focal length is 4.753 to 83.992 mm at f/2.92 to
5.12, with a half field of 38.56 to 2.42 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.7526 | 2.92199 | 38.5613 | 0.6 | 30.6217 | 6.6771 | 5.0339 | 0.876759 |
| 2 | 33.0002 | 3.34254 | 6.2952 | 24.7699 | 4.0296 | 4.5673 | 11.1999 | 0.867011 |
| 3 | 83.9918 | 5.12386 | 2.4247 | 29.6745 | 2.4 | 23.328 | 2.2246 | 0.845713 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.06627 | 1.3177 | 1.84666 / 23.8 | element 1 |
| 2 | 31.48376 | 4.9158 | 1.497 / 81.6 | element 2 |
| 3 | 1728.23379 | 0.15 | air |  |
| 4 | 27.88601 | 3.3597 | 1.73057 / 52.7 | element 3 |
| 5 | 60.86419 | d5 | air |  |
| 6 | 39.64833 | 0.7 | 2.0006 / 25.5 | element 4 |
| 7 | 7.55348 | 4.4 | air | asphere |
| 8 | -22.27615 | 0.9883 | 1.72949 / 53 | element 5 |
| 9 | 16.58189 | 0.6721 | air |  |
| 10 | 16.63263 | 1.9486 | 1.94595 / 18 | element 6 |
| 11 | -137.62919 | d11 | air |  |
| 12 | infinity | 1.2 | air | stop |
| 13 | 8.51724 | 1.7945 | 1.68197 / 56.2 | element 7 |
| 14 | 134.42539 | 2.461 | air |  |
| 15 | 10.64755 | 2.0061 | 1.67606 / 53.7 | element 8, asphere |
| 16 | -8.26781 | 0.4533 | 1.72936 / 32.4 | element 9 |
| 17 | 6.74795 | d17 | air |  |
| 18 | 12.89946 | 2.5 | 1.53888 / 65.5 | element 10, asphere |
| 19 | -15.41242 | 0.45 | 1.84541 / 24.2 | element 11 |
| 20 | -29.55429 | d20 | air |  |
| 21 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -2.3339E-05 | -1.61626E-06 | 4.05408E-08 | -7.54173E-10 |
| 15 | 0 | -3.37336E-04 | -2.4126E-06 | -4.80071E-07 | 1.21221E-08 |
| 18 | 0 | -2.10927E-05 | 1.48017E-06 | -1.82833E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7526 | mm | 0.019 | printed | TABLE-US-00018 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.87657 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.5613 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00018 or the text next to it |
| f_2 | focal length | position 2 | 33.0002 | mm | 0.132 | printed | TABLE-US-00018 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.867 | mm | 0.0165 | printed | TABLE-US-00018 or the text next to it |
| f_3 | focal length | position 3 | 83.9918 | mm | 0.336 | printed | TABLE-US-00018 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.84665 | mm | 0.042 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
