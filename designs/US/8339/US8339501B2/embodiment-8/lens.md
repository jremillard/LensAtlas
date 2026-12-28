# Zoom lens, 18 elements, 4.634 to 106.096 mm, f/2.9 to 5.49

- lens: US8339501B2/embodiment-8
- source: US8339501B2
- example: Embodiment 8, TABLE-US-00023 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.634 to 106.096
- f_number: 2.9 to 5.49
- half_field_deg: 42.04 to 2.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 18 elements and 3 aspheric surfaces. The focal length is 4.634 to 106.096 mm at f/2.9 to
5.49, with a half field of 42.04 to 2.09 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d16 | d25 | d29 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.6338 | 2.89777 | 42.0388 | 0.5323 | 33.5403 | 8.6948 | 7.8732 | 0.900734 |
| 2 | 22.0471 | 3.84034 | 10.0328 | 24.5469 | 8.7735 | 12.4808 | 16.2761 | 0.90132 |
| 3 | 106.0956 | 5.48947 | 2.0942 | 40.6658 | 2.0424 | 35.391 | 8.2887 | 0.886141 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 155.964 | 1.25 | 1.90366 / 31.3 | element 1 |
| 2 | 58.97 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 58.97 | 4.097 | 1.48749 / 70.4 | element 3 |
| 4 | -384.483 | 0.15 | air |  |
| 5 | 58.836 | 3.206 | 1.497 / 81.6 | element 4 |
| 6 | 484.128 | 0.15 | air |  |
| 7 | 34.505 | 3.444 | 1.497 / 81.6 | element 5 |
| 8 | 91.198 | d8 | air |  |
| 9 | 5000 | 1.2 | 1.8047 / 41 | element 6, asphere |
| 10 | 7.407 | 4.637 | air | asphere |
| 11 | -20.991 | 0.7 | 1.7725 / 49.6 | element 7 |
| 12 | 25.059 | 0.01 | 1.56732 / 42.8 | element 8 |
| 13 | 25.059 | 1.225 | 1.94595 / 18 | element 9 |
| 14 | 71.587 | 0.16 | air |  |
| 15 | 20.556 | 1.484 | 1.92286 / 20.9 | element 10 |
| 16 | 83.831 | d16 | air |  |
| 17 | infinity | 1.2 | air | stop |
| 18 | 14.4 | 1.772 | 1.58332 / 59.1 | element 11, asphere |
| 19 | -56.819 | 3.653 | air |  |
| 20 | 20.569 | 1.536 | 1.60311 / 60.7 | element 12 |
| 21 | -28.25 | 0.01 | 1.56732 / 42.8 | element 13 |
| 22 | -28.25 | 0.7 | 1.8061 / 33.3 | element 14 |
| 23 | 14.2 | 0.552 | air |  |
| 24 | 203.517 | 1.375 | 1.497 / 81.6 | element 15 |
| 25 | -16.394 | d25 | air |  |
| 26 | 20.747 | 2.163 | 1.60311 / 60.7 | element 16 |
| 27 | -24.832 | 0.01 | 1.56732 / 42.8 | element 17 |
| 28 | -24.832 | 0.6 | 1.71736 / 29.5 | element 18 |
| 29 | -132.335 | d29 | air |  |
| 30 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 9 | 0 | 1.92281E-04 | -4.38768E-06 | 6.19331E-08 | -5.38323E-10 | 1.99361E-12 | 0 | 0 |
| 10 | 0.0581002 | 1.42092E-04 | -6.2039E-07 | -1.89571E-07 | 7.66126E-09 | -1.41926E-10 | 0 | 0 |
| 18 | 0 | -7.37751E-05 | -1.80497E-07 | 7.216E-09 | 2.49759E-10 | 1.93501E-11 | 2.16158E-14 | -1.01692E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6338 | mm | 0.0185 | printed | TABLE-US-00023 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.90075 | mm | 0.006 | printed | TABLE-US-00023 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.0388 deg, position 1 | 3.7 | mm | 0.074 | printed | TABLE-US-00023 or the text next to it |
| f_2 | focal length | position 2 | 22.0471 | mm | 0.0882 | printed | TABLE-US-00023 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.9014 | mm | 0.011 | printed | TABLE-US-00023 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.0328 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00023 or the text next to it |
| f_3 | focal length | position 3 | 106.0956 | mm | 0.424 | printed | TABLE-US-00023 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.88723 | mm | 0.053 | printed | TABLE-US-00023 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.0942 deg, position 3 | 3.9 | mm | 0.078 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
