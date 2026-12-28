# Zoom lens, 12 elements, 14.401 to 40.524 mm, f/3.62 to 5.71

- lens: US8867145B2/embodiment-1
- source: US8867145B2
- example: Embodiment 1, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.401 to 40.524
- f_number: 3.62 to 5.71
- half_field_deg: 39.81 to 14.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus, and camera system". It has 12 elements and 2 aspheric surfaces. The focal length is
14.401 to 40.524 mm at f/3.62 to 5.71, with a half field of 39.81 to 14.77 degrees. The table gives
3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 14.4006 | 3.62154 | 39.8141 | 0.4 | 4.2923 | 11.8713 | 24.098818 |
| 2 | 24.1581 | 4.6473 | 24.3766 | 7.7101 | 3.6969 | 6.1526 | 32.834354 |
| 3 | 40.5238 | 5.71166 | 14.7748 | 15.6769 | 4.6923 | 1.6 | 44.274686 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.0803 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 24.3599 | 5.6319 | 1.58913 / 61.3 | element 2 |
| 3 | 600 | d3 | air |  |
| 4 | 48.8556 | 0.7 | 1.7725 / 49.6 | element 3 |
| 5 | 8.6705 | 4.654 | air |  |
| 6 | -284.5624 | 0.7 | 1.8042 / 46.5 | element 4 |
| 7 | 17.2295 | 0.5394 | air |  |
| 8 | 14.0087 | 2.969 | 1.84666 / 23.8 | element 5 |
| 9 | 124.0383 | d9 | air |  |
| 10 | -28.8059 | 0.7 | 1.7725 / 49.6 | element 6 |
| 11 | -96.3641 | d11 | air |  |
| 12 | 320.7614 | 1.4746 | 1.6968 / 55.5 | element 7 |
| 13 | -49.6244 | 1.95 | air |  |
| 14 | infinity | 0.9 | air | stop |
| 15 | 16.6481 | 3.2012 | 1.6968 / 55.5 | element 8 |
| 16 | -14.4752 | 0.7 | 1.8061 / 33.3 | element 9 |
| 17 | 80.1865 | 6.2432 | air |  |
| 18 | -81.8749 | 1.5 | 1.5436 / 56 | element 10, asphere |
| 19 | -32.8802 | 2.9423 | air | asphere |
| 20 | 21.6061 | 4.6933 | 1.5168 / 64.2 | element 11 |
| 21 | -8.33 | 0.7 | 1.713 / 53.9 | element 12 |
| 22 | -132.1018 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 18 | 0 | 1.33886E-04 | 3.2457E-06 | -7.64286E-08 |
| 19 | 0 | 1.15737E-04 | 3.02082E-06 | -8.18542E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4006 | mm | 0.0576 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 24.09844 | mm | 0.0964 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.8141 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 24.1581 | mm | 0.0966 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 32.83383 | mm | 0.131 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 40.5238 | mm | 0.162 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 44.27395 | mm | 0.177 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
