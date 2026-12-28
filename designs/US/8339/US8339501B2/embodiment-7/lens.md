# Zoom lens, 16 elements, 4.635 to 106.141 mm, f/2.9 to 5.4

- lens: US8339501B2/embodiment-7
- source: US8339501B2
- example: Embodiment 7, TABLE-US-00020 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.635 to 106.141
- f_number: 2.9 to 5.4
- half_field_deg: 42.29 to 2.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 16 elements and 3 aspheric surfaces. The focal length is 4.635 to 106.141 mm at f/2.9 to 5.4,
with a half field of 42.29 to 2.09 degrees. The table gives 3 positions.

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
| 1 | 4.6352 | 2.90149 | 42.2938 | 0.5323 | 31.0706 | 3 | 8.4185 | 7.4816 | 0.914685 |
| 2 | 22.0851 | 3.56092 | 9.9964 | 24.369 | 6.7854 | 1.9555 | 12.3842 | 15.9395 | 0.906593 |
| 3 | 106.1415 | 5.3991 | 2.0897 | 40.8201 | 2.0424 | 0 | 33.8505 | 7.6022 | 0.877674 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.152 | 1.25 | 1.90366 / 31.3 | element 1 |
| 2 | 48.428 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 48.428 | 3.798 | 1.497 / 81.6 | element 3 |
| 4 | 311.179 | 0.15 | air |  |
| 5 | 54.083 | 3.651 | 1.497 / 81.6 | element 4 |
| 6 | 934.644 | 0.15 | air |  |
| 7 | 39.317 | 3.019 | 1.618 / 63.4 | element 5 |
| 8 | 98.259 | d8 | air |  |
| 9 | 5000 | 1.2 | 1.8047 / 41 | element 6, asphere |
| 10 | 7.113 | 4.637 | air | asphere |
| 11 | -24.912 | 0.7 | 1.7725 / 49.6 | element 7 |
| 12 | 23.176 | 0.103 | air |  |
| 13 | 16.099 | 2.112 | 1.92286 / 20.9 | element 8 |
| 14 | -388.783 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | infinity | 1.2 | air |  |
| 17 | 14.532 | 1.772 | 1.58332 / 59.1 | element 9, asphere |
| 18 | -54.344 | 4.254 | air |  |
| 19 | 20.88 | 1.536 | 1.60311 / 60.7 | element 10 |
| 20 | -28.079 | 0.01 | 1.56732 / 42.8 | element 11 |
| 21 | -28.079 | 0.7 | 1.8061 / 33.3 | element 12 |
| 22 | 14.143 | 0.552 | air |  |
| 23 | 119.277 | 1.375 | 1.497 / 81.6 | element 13 |
| 24 | -17.018 | d24 | air |  |
| 25 | 20.05 | 2.163 | 1.60311 / 60.7 | element 14 |
| 26 | -24.434 | 0.01 | 1.56732 / 42.8 | element 15 |
| 27 | -24.434 | 0.6 | 1.71736 / 29.5 | element 16 |
| 28 | -146.692 | d28 | air |  |
| 29 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 9 | 0 | 1.59193E-04 | -3.8184E-06 | 5.83992E-08 | -5.32862E-10 | 1.96699E-12 | 0 | 0 |
| 10 | -0.239582 | 1.91906E-04 | 2.1153E-06 | -2.54312E-07 | 1.07548E-08 | -1.55202E-10 | 0 | 0 |
| 17 | 0 | -6.95929E-05 | 5.03545E-07 | -1.06117E-07 | 5.80529E-09 | 1.0658E-10 | -1.8156E-11 | 3.92363E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6352 | mm | 0.0185 | printed | TABLE-US-00020 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.91469 | mm | 0.006 | printed | TABLE-US-00020 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.2938 deg, position 1 | 3.7 | mm | 0.074 | printed | TABLE-US-00020 or the text next to it |
| f_2 | focal length | position 2 | 22.0851 | mm | 0.0883 | printed | TABLE-US-00020 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.90666 | mm | 0.011 | printed | TABLE-US-00020 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.9964 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00020 or the text next to it |
| f_3 | focal length | position 3 | 106.1415 | mm | 0.425 | printed | TABLE-US-00020 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.87891 | mm | 0.0531 | printed | TABLE-US-00020 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.0897 deg, position 3 | 3.9 | mm | 0.078 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
