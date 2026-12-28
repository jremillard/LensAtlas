# Zoom lens, 18 elements, 4.638 to 106.291 mm, f/2.9 to 5.4

- lens: US8339501B2/embodiment-1
- source: US8339501B2
- example: Embodiment 1, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.638 to 106.291
- f_number: 2.9 to 5.4
- half_field_deg: 41.66 to 2.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 18 elements and 3 aspheric surfaces. The focal length is 4.638 to 106.291 mm at f/2.9 to 5.4,
with a half field of 41.66 to 2.09 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 | d17 | d26 | d30 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.638 | 2.9033 | 41.6646 | 0.5323 | 30.5211 | 3 | 8.05 | 7.9285 | 0.903024 |
| 2 | 22.0088 | 3.62516 | 10.0144 | 24.369 | 7.0845 | 1.9555 | 13.2546 | 15.8567 | 0.901098 |
| 3 | 106.2908 | 5.40231 | 2.0889 | 40.8201 | 2.0424 | 0 | 33.92 | 8.3061 | 0.864939 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 156.317 | 1.25 | 1.90366 / 31.3 | element 1 |
| 2 | 58.664 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 58.664 | 4.105 | 1.48749 / 70.4 | element 3 |
| 4 | -372.718 | 0.15 | air |  |
| 5 | 59.139 | 3.181 | 1.497 / 81.6 | element 4 |
| 6 | 514.429 | 0.15 | air |  |
| 7 | 34.995 | 3.431 | 1.497 / 81.6 | element 5 |
| 8 | 95.594 | d8 | air |  |
| 9 | 5000 | 1.2 | 1.8047 / 41 | element 6, asphere |
| 10 | 7.362 | 4.637 | air | asphere |
| 11 | -21.172 | 0.7 | 1.7725 / 49.6 | element 7 |
| 12 | 25.975 | 0.01 | 1.56732 / 42.8 | element 8 |
| 13 | 25.975 | 1.225 | 1.94595 / 18 | element 9 |
| 14 | 72.482 | 0.16 | air |  |
| 15 | 20.668 | 1.484 | 1.92286 / 20.9 | element 10 |
| 16 | 87.788 | d16 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | infinity | 1.2 | air |  |
| 19 | 14.645 | 1.772 | 1.58332 / 59.1 | element 11, asphere |
| 20 | -54.553 | 4.254 | air |  |
| 21 | 20.589 | 1.536 | 1.60311 / 60.7 | element 12 |
| 22 | -27.819 | 0.01 | 1.56732 / 42.8 | element 13 |
| 23 | -27.819 | 0.7 | 1.8061 / 33.3 | element 14 |
| 24 | 14.188 | 0.552 | air |  |
| 25 | 119.994 | 1.375 | 1.497 / 81.6 | element 15 |
| 26 | -17.321 | d26 | air |  |
| 27 | 20.411 | 2.163 | 1.60311 / 60.7 | element 16 |
| 28 | -25.371 | 0.01 | 1.56732 / 42.8 | element 17 |
| 29 | -25.371 | 0.6 | 1.71736 / 29.5 | element 18 |
| 30 | -143.247 | d30 | air |  |
| 31 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 9 | 0 | 1.92281E-04 | -4.38768E-06 | 6.19331E-08 | -5.38323E-10 | 1.99361E-12 | 0 | 0 |
| 10 | 0.0581002 | 1.30724E-04 | -3.47611E-07 | -2.18393E-07 | 8.34604E-09 | -1.51391E-10 | 0 | 0 |
| 19 | 0 | -7.27276E-05 | 2.36358E-07 | 5.49604E-09 | -4.41183E-10 | -8.74528E-12 | -1.14363E-13 | 1.02006E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.638 | mm | 0.0186 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.90304 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.6646 deg, position 1 | 3.7 | mm | 0.074 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 22.0088 | mm | 0.088 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.90118 | mm | 0.011 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.0144 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 106.2908 | mm | 0.425 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.86601 | mm | 0.0531 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.0889 deg, position 3 | 3.9 | mm | 0.078 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
