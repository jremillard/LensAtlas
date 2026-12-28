# Zoom lens, 18 elements, 12.3 to 34.5 mm, f/3.6 to 4.6

- lens: US7248416B2/table-11
- source: US7248416B2
- example: Table 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.3 to 34.5
- f_number: 3.6 to 4.6
- half_field_deg: 50.3 to 22.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Wide-angle zoom lens system". It has 18 elements
and 3 aspheric surfaces. The focal length is 12.3 to 34.5 mm at f/3.6 to 4.6, with a half field of
50.3 to 22.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d16 | d22 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 12.3 | 3.6 | 50.3 | 33.28 | 2.74 | 6.73 | 37.910154 |
| 2 | 20 | 4.1 | 35.3 | 13.95 | 6.13 | 5.34 | 46.580968 |
| 3 | 34.5 | 4.6 | 22.1 | 2.5 | 12.28 | 2.2 | 61.639055 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.19 | 2.1 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 27.981 | 5.77 | air |  |
| 3 | 73.019 | 1.7 | 1.63369 / 61.1 | element 2 |
| 4 | 21.41 | 9.09 | air |  |
| 5 | 8824.983 | 2.09 | 1.78385 / 33.9 | element 3 |
| 6 | -102.798 | 1.9 | 1.729 / 54.9 | element 4 |
| 7 | 35.805 | 2.93 | air | asphere |
| 8 | 40.321 | 2.72 | 1.80518 / 25.4 | element 5 |
| 9 | 103.837 | d9 | air |  |
| 10 | infinity | 1.49 | air | stop in the patent, stop |
| 11 | 37.851 | 1 | 1.80518 / 25.4 | 10 in the patent, element 6 |
| 12 | 20.378 | 3.27 | 1.53586 / 46.7 | 11 in the patent, element 7 |
| 13 | -176.055 | 0.62 | air | 12 in the patent |
| 14 | 24.445 | 5.09 | 1.497 / 81.6 | 13 in the patent, element 8 |
| 15 | -16.937 | 1 | 1.77334 / 44.4 | 14 in the patent, element 9 |
| 16 | -29.477 | d16 | air | 15 in the patent |
| 17 | -41.709 | 2.53 | 1.84666 / 23.8 | 16 in the patent, element 10 |
| 18 | -12.933 | 1 | 1.80094 / 36.7 | 17 in the patent, element 11 |
| 19 | 193.766 | 0.91 | air | 18 in the patent |
| 20 | -37.151 | 1 | 1.804 / 46.6 | 19 in the patent, element 12 |
| 21 | 19.508 | 2.32 | 1.80518 / 25.4 | 20 in the patent, element 13 |
| 22 | -331.192 | d22 | air | 21 in the patent |
| 23 | 48.506 | 4.53 | 1.497 / 81.6 | 22 in the patent, element 14 |
| 24 | -18.483 | 0.1 | air | 23 in the patent |
| 25 | -60.036 | 4.94 | 1.48749 / 70.2 | 24 in the patent, element 15 |
| 26 | -13.314 | 1 | 1.80518 / 25.4 | 25 in the patent, element 16 |
| 27 | -39.403 | 0.1 | air | 26 in the patent |
| 28 | -240.114 | 0.1 | 1.52972 / 42.7 | 27 in the patent, element 17, asphere |
| 29 | -240.114 | 2.03 | 1.48749 / 70.2 | 28 in the patent, element 18 |
| 30 | -54.185 | d30 | air | 29 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.3782E-05 | -1.9168E-08 | 2.2444E-11 | -1.0758E-14 |
| 7 | 0 | 7.9751E-06 | -4.1761E-08 | 3.8509E-11 | 2.8352E-14 |
| 28 | 0 | -1.6112E-05 | -2.2033E-08 | 1.5801E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.3 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.9 | mm | 0.152 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.58 | mm | 0.186 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 34.5 | mm | 0.138 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 61.62 | mm | 0.246 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  number of surfaces.
