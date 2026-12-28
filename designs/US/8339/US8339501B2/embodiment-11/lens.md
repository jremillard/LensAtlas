# Zoom lens, 16 elements, 4.637 to 107.573 mm, f/2.9 to 5.41

- lens: US8339501B2/embodiment-11
- source: US8339501B2
- example: Embodiment 11, TABLE-US-00032 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.637 to 107.573
- f_number: 2.9 to 5.41
- half_field_deg: 42.21 to 2.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 16 elements and 3 aspheric surfaces. The focal length is 4.637 to 107.573 mm at f/2.9 to
5.41, with a half field of 42.21 to 2.06 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d15 | d24 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.6372 | 2.90309 | 42.2149 | 0.5323 | 31.053 | 3 | 8.5033 | 7.5831 | 0.91667 |
| 2 | 22.1319 | 3.53224 | 9.946 | 24.369 | 6.5733 | 1.9555 | 12.0958 | 16.2375 | 0.910481 |
| 3 | 107.5734 | 5.41392 | 2.059 | 40.8201 | 2.0424 | 0 | 34.1437 | 7.5698 | 0.470216 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.64 | 1.25 | 1.90366 / 31.3 | element 1 |
| 2 | 46.695 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 46.695 | 3.901 | 1.48749 / 70.4 | element 3 |
| 4 | 304.541 | 0.15 | air |  |
| 5 | 53.097 | 3.651 | 1.497 / 81.6 | element 4 |
| 6 | infinity | 0.15 | air |  |
| 7 | 39.66 | 3.019 | 1.618 / 63.4 | element 5 |
| 8 | 101.975 | d8 | air |  |
| 9 | 5000 | 1.2 | 1.8047 / 41 | element 6, asphere |
| 10 | 7.128 | 4.637 | air | asphere |
| 11 | -23.779 | 0.7 | 1.7725 / 49.6 | element 7 |
| 12 | 24.252 | 0.085 | air |  |
| 13 | 16.496 | 2.09 | 1.92286 / 20.9 | element 8 |
| 14 | -244.766 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | infinity | 1.2 | air |  |
| 17 | 14.165 | 1.772 | 1.58332 / 59.1 | element 9, asphere |
| 18 | -64.376 | 4.254 | air |  |
| 19 | 21.592 | 1.536 | 1.60311 / 60.7 | element 10 |
| 20 | -29.17 | 0.01 | 1.56732 / 42.8 | element 11 |
| 21 | -29.17 | 0.7 | 1.8061 / 33.3 | element 12 |
| 22 | 14.091 | 0.552 | air |  |
| 23 | 94.8 | 1.375 | 1.497 / 81.6 | element 13 |
| 24 | -16.813 | d24 | air |  |
| 25 | 20.202 | 2.163 | 1.60311 / 60.7 | element 14 |
| 26 | -24.284 | 0.01 | 1.56732 / 42.8 | element 15 |
| 27 | -24.284 | 0.6 | 1.71736 / 29.5 | element 16 |
| 28 | -131.651 | d28 | air |  |
| 29 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 9 | 0 | 1.52329E-04 | -3.63781E-06 | 5.69081E-08 | -5.40762E-10 | 2.06397E-12 | 0 | 0 |
| 10 | -0.121767 | 1.44503E-04 | 5.94662E-07 | -2.13992E-07 | 9.91029E-09 | -1.64082E-10 | 0 | 0 |
| 17 | 0 | -6.59273E-05 | 3.95252E-08 | -1.12415E-07 | 6.62729E-09 | 1.50793E-10 | -1.79226E-11 | 2.59787E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6372 | mm | 0.0185 | printed | TABLE-US-00032 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.91668 | mm | 0.006 | printed | TABLE-US-00032 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.2149 deg, position 1 | 3.7 | mm | 0.074 | printed | TABLE-US-00032 or the text next to it |
| f_2 | focal length | position 2 | 22.1319 | mm | 0.0885 | printed | TABLE-US-00032 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.91053 | mm | 0.0111 | printed | TABLE-US-00032 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.946 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00032 or the text next to it |
| f_3 | focal length | position 3 | 107.5734 | mm | 0.43 | printed | TABLE-US-00032 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.47108 | mm | 0.0538 | printed | TABLE-US-00032 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.059 deg, position 3 | 3.9 | mm | 0.078 | printed | TABLE-US-00032 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
