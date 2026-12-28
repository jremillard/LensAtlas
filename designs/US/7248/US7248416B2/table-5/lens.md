# Zoom lens, 16 elements, 12.3 to 34.66 mm, f/3.6 to 4.6

- lens: US7248416B2/table-5
- source: US7248416B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.3 to 34.66
- f_number: 3.6 to 4.6
- half_field_deg: 50.7 to 21.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Wide-angle zoom lens system". It has 16 elements
and 3 aspheric surfaces. The focal length is 12.3 to 34.66 mm at f/3.6 to 4.6, with a half field of
50.7 to 21.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d14 | d21 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 12.3 | 3.6 | 50.7 | 34.57 | 2.2 | 7.7 | 37.900959 |
| 2 | 20 | 4.1 | 35.2 | 13.91 | 6.51 | 6.93 | 45.761097 |
| 3 | 34.66 | 4.6 | 21.9 | 2.5 | 16.33 | 2.2 | 57.884912 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.265 | 1.7 | 1.804 / 46.6 | element 1 |
| 2 | 30.165 | 1.03 | air | asphere |
| 3 | 55.67 | 1.5 | 1.71741 / 54.4 | element 2 |
| 4 | 25.427 | 12.23 | air |  |
| 5 | -70.612 | 1.8 | 1.67536 / 57.1 | element 3 |
| 6 | 48.166 | 2.43 | air | asphere |
| 7 | 46.386 | 3 | 1.84697 / 23.9 | element 4 |
| 8 | 159.463 | d8 | air |  |
| 9 | 46.552 | 1 | 1.80518 / 25.4 | element 5 |
| 10 | 38.847 | 2.72 | 1.48757 / 70.3 | element 6 |
| 11 | -21079.764 | 0.1 | air |  |
| 12 | 24.607 | 3.95 | 1.5161 / 63.2 | element 7 |
| 13 | -18.496 | 1 | 1.805 / 33.3 | element 8 |
| 14 | -33.133 | d14 | air |  |
| 15 | infinity | 1.5 | air | stop in the patent, stop |
| 16 | -33.406 | 2.4 | 1.84691 / 23.8 | 15 in the patent, element 9 |
| 17 | -11.731 | 1 | 1.79706 / 44 | 16 in the patent, element 10 |
| 18 | 397.757 | 0.39 | air | 17 in the patent |
| 19 | -105.116 | 1 | 1.804 / 46.6 | 18 in the patent, element 11 |
| 20 | 52.163 | 1.9 | 1.54642 / 46.3 | 19 in the patent, element 12 |
| 21 | -250.221 | d21 | air | 20 in the patent |
| 22 | -541.821 | 3.53 | 1.56907 / 71.3 | 21 in the patent, element 13 |
| 23 | -18.581 | 0.1 | air | 22 in the patent |
| 24 | -23.884 | 4.48 | 1.48749 / 70.2 | 23 in the patent, element 14 |
| 25 | -12.445 | 1 | 1.80518 / 25.4 | 24 in the patent, element 15 |
| 26 | -28.671 | 0.1 | air | 25 in the patent |
| 27 | 231.912 | 2.88 | 1.75001 / 52.9 | 26 in the patent, element 16, asphere |
| 28 | -46.797 | d28 | air | 27 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -3.0737E-05 | 2.4909E-08 | -1.4887E-11 | -2.5869E-15 |
| 6 | 0 | 3.2117E-05 | -5.9408E-08 | 1.1958E-10 | -2.3576E-13 |
| 27 | 0 | -2.7122E-06 | 1.7648E-09 | 2.2312E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.9 | mm | 0.152 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 45.76 | mm | 0.183 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 34.66 | mm | 0.139 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 57.89 | mm | 0.232 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  number of surfaces.
- Surface 6 A6 is printed as -0.59408 x 10^-6, a misprint: -0.59408 x 10^-7 is used (the telephoto
  axis spot is over 20 times smaller with it).
