# Zoom lens, 8 elements, 6.134 to 40.121 mm, f/3.36 to 5.84

- lens: US8325425B2/table-14
- source: US8325425B2
- example: Table 14, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.134 to 40.121
- f_number: 3.36 to 5.84
- half_field_deg: 35.06 to 5.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 4 aspheric surfaces. The focal length is 6.134 to 40.121 mm at f/3.36 to 5.84,
with a half field of 35.06 to 5.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d7 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.1338 | 3.35969 | 35.0631 | 0.5 | 17.0651 | 3.8959 | 5.6117 | 0.494692 |
| 2 | 15.6371 | 3.84965 | 13.8718 | 11.4355 | 5.3765 | 4.3424 | 7.8582 | 0.537753 |
| 3 | 40.1213 | 5.84335 | 5.4025 | 18.9917 | 1.45 | 17.9582 | 2.6709 | 0.504292 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.31776 | 0.8 | 1.92286 / 20.9 | element 1 |
| 2 | 18.23858 | 2.9 | 1.7725 / 49.6 | element 2 |
| 3 | 141.436 | d3 | air |  |
| 4 | -74.12426 | 0.95 | 1.85976 / 40.6 | element 3, asphere |
| 5 | 5.92627 | 1.4714 | air | asphere |
| 6 | 8.2892 | 1.7 | 2.14422 / 17.5 | element 4 |
| 7 | 12.83109 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.63999 | 2.45 | 1.80139 / 45.4 | element 5, asphere |
| 10 | 11.40598 | 0.5 | 1.92286 / 20.9 | element 6 |
| 11 | 4.08736 | 0.48 | air |  |
| 12 | 11.58038 | 1.5 | 1.8042 / 46.5 | element 7 |
| 13 | -46.42335 | d13 | air |  |
| 14 | 16.70893 | 1.7 | 1.8061 / 40.7 | element 8, asphere |
| 15 | -271.1035 | d15 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 8.0093E-05 | -8.24171E-07 | 7.0248E-09 | 0 |
| 5 | -2.80748 | 1.5117E-03 | -1.93182E-05 | 3.79463E-07 | -1.27953E-09 |
| 9 | -0.381122 | 1.92672E-05 | 2.36355E-05 | -5.76293E-06 | 5.76364E-07 |
| 14 | 0 | 5.48957E-05 | 4.0048E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.1338 | mm | 0.0245 | printed | TABLE-US-00014 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.49471 | mm | 0.006 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.0631 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 15.6371 | mm | 0.0625 | printed | TABLE-US-00014 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.53782 | mm | 0.00782 | printed | TABLE-US-00014 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.8718 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 40.1213 | mm | 0.16 | printed | TABLE-US-00014 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.50457 | mm | 0.0201 | printed | TABLE-US-00014 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.4025 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
