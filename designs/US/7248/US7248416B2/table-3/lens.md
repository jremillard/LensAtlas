# Zoom lens, 18 elements, 12.3 to 34.5 mm, f/3.6 to 5.9

- lens: US7248416B2/table-3
- source: US7248416B2
- example: Table 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.3 to 34.5
- f_number: 3.6 to 5.9
- half_field_deg: 50.6 to 22.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Wide-angle zoom lens system". It has 18 elements
and 3 aspheric surfaces. The focal length is 12.3 to 34.5 mm at f/3.6 to 5.9, with a half field of
50.6 to 22.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d11 | d16 | d23 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 12.3 | 3.6 | 50.6 | 28.88 | 2.12 | 12.39 | 37.894228 |
| 2 | 18 | 4 | 38.8 | 15.13 | 5.36 | 9.15 | 44.275905 |
| 3 | 34.5 | 5.9 | 22.2 | 2.74 | 12.31 | 2.2 | 63.250181 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 472.11 | 2.55 | 1.805 / 39.1 | element 1 |
| 2 | -1687.632 | 0.2 | air |  |
| 3 | 71.142 | 2 | 1.804 / 46.6 | element 2 |
| 4 | 18.101 | 6.76 | air |  |
| 5 | 40.578 | 2.2 | 1.52538 / 56.3 | element 3 |
| 6 | 19 | 9.72 | air | asphere |
| 7 | 380.093 | 1.8 | 1.7725 / 49.9 | element 4 |
| 8 | 21.914 | 0.2 | 1.52972 / 42.7 | element 5 |
| 9 | 21.914 | 0.5 | air | asphere |
| 10 | 21.732 | 4.33 | 1.601 / 37.9 | element 6 |
| 11 | 188.578 | d11 | air |  |
| 12 | 40.496 | 1.2 | 1.84666 / 23.8 | element 7 |
| 13 | 16.523 | 3.34 | 1.54256 / 46.7 | element 8 |
| 14 | -53.591 | 5.83 | air |  |
| 15 | 29.502 | 2.98 | 1.55205 / 46.3 | element 9 |
| 16 | -42.055 | d16 | air |  |
| 17 | infinity | 1 | air | stop in the patent, stop |
| 18 | -60.277 | 2.02 | 1.80518 / 25.4 | 17 in the patent, element 10 |
| 19 | -16.901 | 1.1 | 1.804 / 46.6 | 18 in the patent, element 11 |
| 20 | 69.174 | 0.85 | air | 19 in the patent |
| 21 | -37.477 | 1.1 | 1.75695 / 42.2 | 20 in the patent, element 12 |
| 22 | 19.81 | 2.06 | 1.80518 / 25.4 | 21 in the patent, element 13 |
| 23 | -174.266 | d23 | air | 22 in the patent |
| 24 | 34.447 | 4.64 | 1.497 / 81.6 | 23 in the patent, element 14 |
| 25 | -23.203 | 0.1 | air | 24 in the patent |
| 26 | 726.371 | 5.25 | 1.48749 / 70.2 | 25 in the patent, element 15 |
| 27 | -15.244 | 1.2 | 1.835 / 29.1 | 26 in the patent, element 16 |
| 28 | 69.568 | 0.74 | air | 27 in the patent |
| 29 | 190.169 | 0.1 | 1.52972 / 42.7 | 28 in the patent, element 17, asphere |
| 30 | 190.169 | 4.26 | 1.48749 / 70.2 | 29 in the patent, element 18 |
| 31 | -21.27 | d31 | air | 30 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -3.4238E-05 | -7.1547E-09 | -1.0324E-10 |
| 9 | 0 | -7.7559E-07 | -4.5921E-08 | 2.4198E-11 |
| 29 | 0 | -2.3297E-05 | 1.9028E-09 | 1.4837E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.9 | mm | 0.152 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 44.27 | mm | 0.177 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 34.5 | mm | 0.138 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 63.27 | mm | 0.253 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  number of surfaces.
