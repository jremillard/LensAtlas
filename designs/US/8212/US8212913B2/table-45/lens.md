# Zoom lens, 11 elements, 4.753 to 82.545 mm, f/2.92 to 4.58

- lens: US8212913B2/table-45
- source: US8212913B2
- example: Table 45, TABLE-US-00045 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.753 to 82.545
- f_number: 2.92 to 4.58
- half_field_deg: 38.57 to 2.48
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 11 elements and 3 aspheric surfaces. The focal length is 4.753 to 82.545 mm at f/2.92 to
4.58, with a half field of 38.57 to 2.48 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.7535 | 2.91632 | 38.5729 | 0.6 | 30.4225 | 7.1164 | 5.6389 | 0.881646 |
| 2 | 33.0068 | 3.40741 | 6.2793 | 25.7167 | 3.7366 | 5.2988 | 12.0307 | 0.877166 |
| 3 | 82.5448 | 4.58326 | 2.4761 | 31.984 | 2.1 | 20.8442 | 3.4581 | 0.902115 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.86175 | 1.15 | 2.2 / 24 | element 1 |
| 2 | 33.5848 | 4.7749 | 1.497 / 81.6 | element 2 |
| 3 | -1440.30841 | 0.15 | air |  |
| 4 | 29.61518 | 3.4468 | 1.7574 / 47.6 | element 3 |
| 5 | 80.22125 | d5 | air |  |
| 6 | 25.61075 | 0.7 | 2 / 40 | element 4 |
| 7 | 8.56646 | 4.2794 | air |  |
| 8 | -19.98111 | 0.8 | 2 / 40 | element 5 |
| 9 | 18.92597 | 1.4494 | air |  |
| 10 | 23.39905 | 1.7393 | 1.99537 / 20.7 | element 6, asphere |
| 11 | -57.02638 | 0.3 | air |  |
| 12 | infinity | d12 | air |  |
| 13 | infinity | 1.2 | air | stop |
| 14 | 8.66667 | 1.862 | 1.74753 / 49.3 | element 7 |
| 15 | 227.60274 | 0.9886 | air |  |
| 16 | 10.56566 | 2.0707 | 1.77152 / 45.4 | element 8, asphere |
| 17 | -10.79646 | 0.611 | 1.80912 / 30.5 | element 9 |
| 18 | 5.83639 | d18 | air |  |
| 19 | 12.75563 | 2.5 | 1.487 / 70.4 | element 10, asphere |
| 20 | -13.32082 | 0.45 | 1.847 / 23.8 | element 11 |
| 21 | -20.84567 | d21 | air |  |
| 22 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 3.25902E-06 | -4.4233E-07 | 5.29636E-09 | -4.31002E-11 |
| 16 | 0 | -2.27404E-04 | -2.77685E-06 | -1.35222E-07 | 2.23934E-09 |
| 19 | 0 | -5.38557E-05 | 2.04635E-06 | -3.36452E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7535 | mm | 0.019 | printed | TABLE-US-00045 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.88178 | mm | 0.006 | printed | TABLE-US-00045 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.5729 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00045 or the text next to it |
| f_2 | focal length | position 2 | 33.0068 | mm | 0.132 | printed | TABLE-US-00045 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.87739 | mm | 0.0165 | printed | TABLE-US-00045 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.2793 deg, position 2 | 3.6 | mm | 0.072 | printed | TABLE-US-00045 or the text next to it |
| f_3 | focal length | position 3 | 82.5448 | mm | 0.33 | printed | TABLE-US-00045 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.90246 | mm | 0.0413 | printed | TABLE-US-00045 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.4761 deg, position 3 | 3.6 | mm | 0.072 | printed | TABLE-US-00045 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
