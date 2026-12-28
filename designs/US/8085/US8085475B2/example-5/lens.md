# Zoom lens, 15 elements, 7.201 to 13.603 mm, f/4.05

- lens: US8085475B2/example-5
- source: US8085475B2
- example: Numerical Example 5, TABLE-US-00025 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.201 to 13.603
- f_number: 4.05
- half_field_deg: 59.02 to 38.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 15 elements and 3 aspheric surfaces. The focal length is 7.201
to 13.603 mm at f/4.05, with a half field of 59.02 to 38.19 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d13 | d21 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.2007 | 4.05157 | 59.0196 | 20.5242 | 3.0469 | 1.9738 | 4.4326 | 15.36971 |
| 2 | 9.8948 | 4.05172 | 48.8263 | 9.1837 | 2.6786 | 2.0576 | 7.9743 | 15.681762 |
| 3 | 13.6032 | 4.05114 | 38.1892 | 1.4783 | 1.4085 | 1.7 | 14.0205 | 15.435588 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.5323 | 2 | 1.8042 / 46.5 | element 1 |
| 2 | 20.5 | 5.2992 | air |  |
| 3 | 24.9313 | 1.8 | 1.8042 / 46.5 | element 2 |
| 4 | 16 | 6.7733 | air |  |
| 5 | 30.0336 | 1.9336 | 1.8047 / 41 | element 3 |
| 6 | 14.1996 | 6.8346 | air | asphere |
| 7 | -81.8075 | 1.2955 | 1.497 / 81.6 | element 4 |
| 8 | 29.3144 | 4.0667 | 1.8061 / 33.3 | element 5 |
| 9 | 213.2632 | d9 | air |  |
| 10 | 19.0572 | 0.7 | 1.72623 / 54.8 | element 6 |
| 11 | 6.9371 | 3.429 | 1.63182 / 34.7 | element 7 |
| 12 | 696.4868 | 1.3557 | air | asphere |
| 13 | infinity | d13 | air | stop |
| 14 | -631.4452 | 0.7 | 1.84666 / 23.8 | element 8 |
| 15 | 17.4173 | 2.506 | 1.53594 / 50.3 | element 9 |
| 16 | -12.2109 | 1.0213 | air |  |
| 17 | -7.3879 | 0.8 | 1.51742 / 52.1 | element 10 |
| 18 | 24.3443 | 4.3993 | 1.497 / 81.6 | element 11 |
| 19 | -10.5045 | 0.2 | air |  |
| 20 | 55.108 | 3.0071 | 1.497 / 81.6 | element 12 |
| 21 | -19.5741 | d21 | air |  |
| 22 | 40.6047 | 1 | 1.58144 / 40.9 | element 13 |
| 23 | 23.9604 | d23 | air |  |
| 24 | 233.5582 | 1 | 1.80518 / 25.5 | element 14 |
| 25 | 34.1109 | 0.77 | air |  |
| 26 | 79.4318 | 2.3208 | 1.525 / 70.3 | element 15 |
| 27 | -28.6784 | d27 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -4.43286E-05 | -1.05536E-07 | -2.37863E-09 | 1.94014E-11 | -8.16832E-14 |
| 12 | 0 | -3.18703E-07 | -1.05633E-06 | -1.7565E-08 | 0 | 0 |
| 27 | 0 | 6.73656E-05 | 4.76084E-07 | -6.30642E-09 | 5.53166E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.2007 | mm | 0.0288 | printed | TABLE-US-00025 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.36996 | mm | 0.0615 | printed | TABLE-US-00025 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 59.0196 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00025 or the text next to it |
| f_2 | focal length | position 2 | 9.8948 | mm | 0.0396 | printed | TABLE-US-00025 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.68211 | mm | 0.0627 | printed | TABLE-US-00025 or the text next to it |
| f_3 | focal length | position 3 | 13.6032 | mm | 0.0544 | printed | TABLE-US-00025 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 15.43608 | mm | 0.0617 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
