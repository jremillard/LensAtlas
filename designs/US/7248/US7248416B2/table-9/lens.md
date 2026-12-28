# Zoom lens, 19 elements, 12.26 to 34.36 mm, f/3.6 to 5.7

- lens: US7248416B2/table-9
- source: US7248416B2
- example: Table 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.26 to 34.36
- f_number: 3.6 to 5.7
- half_field_deg: 50.4 to 22.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Wide-angle zoom lens system". It has 19 elements
and 3 aspheric surfaces. The focal length is 12.26 to 34.36 mm at f/3.6 to 5.7, with a half field of
50.4 to 22.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d11 | d17 | d23 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 12.26 | 3.6 | 50.4 | 30.56 | 2.2 | 11.5 | 38.269262 |
| 2 | 17.96 | 4 | 38.1 | 15.95 | 5.33 | 8.62 | 44.242828 |
| 3 | 34.36 | 5.7 | 22.1 | 2.5 | 11.86 | 2.1 | 62.478043 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.308 | 3.3 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 24.186 | 4.55 | air |  |
| 3 | 47.162 | 1.7 | 1.72916 / 54.7 | element 2 |
| 4 | 21.41 | 6.69 | air |  |
| 5 | -111.822 | 1.5 | 1.805 / 41 | element 3 |
| 6 | -360.039 | 7.62 | air |  |
| 7 | -107.92 | 1.8 | 1.804 / 46.6 | element 4 |
| 8 | 46.561 | 0.1 | 1.52972 / 42.7 | element 5 |
| 9 | 46.561 | 3.39 | air | asphere |
| 10 | 42.07 | 3.12 | 1.65012 / 33.8 | element 6 |
| 11 | -910.711 | d11 | air |  |
| 12 | 46.942 | 1 | 1.84666 / 23.8 | element 7 |
| 13 | 21.143 | 3.68 | 1.517 / 52.8 | element 8 |
| 14 | -46.935 | 0.1 | air |  |
| 15 | 27.005 | 3.06 | 1.55779 / 45.8 | element 9 |
| 16 | -85.366 | 0.57 | air |  |
| 17 | infinity | d17 | air | stop in the patent, stop |
| 18 | -87.582 | 2.02 | 1.805 / 25.1 | 17 in the patent, element 10 |
| 19 | -23.35 | 1 | 1.804 / 46.6 | 18 in the patent, element 11 |
| 20 | 108.766 | 0.81 | air | 19 in the patent |
| 21 | -40.143 | 1 | 1.80499 / 46.8 | 20 in the patent, element 12 |
| 22 | 13.963 | 2.7 | 1.76978 / 32.1 | 21 in the patent, element 13 |
| 23 | -213.856 | d23 | air | 22 in the patent |
| 24 | 32.59 | 4.7 | 1.497 / 81.6 | 23 in the patent, element 14 |
| 25 | -21.79 | 0.1 | air | 24 in the patent |
| 26 | -151.933 | 4.89 | 1.497 / 81.6 | 25 in the patent, element 15 |
| 27 | -14.615 | 1 | 1.805 / 33.8 | 26 in the patent, element 16 |
| 28 | -38.844 | 0.4 | air | 27 in the patent |
| 29 | -131.487 | 0.1 | 1.52972 / 42.7 | 28 in the patent, element 17, asphere |
| 30 | -131.487 | 1.2 | 1.834 / 37.2 | 29 in the patent, element 18 |
| 31 | 21.131 | 4.83 | 1.48749 / 70.2 | 30 in the patent, element 19 |
| 32 | -35.81 | d32 | air | 31 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.3779E-05 | -1.808E-08 | 2.2254E-11 | -1.0645E-14 |
| 9 | 0 | 1.2062E-05 | -2.4889E-08 | -2.1219E-10 | 1.0481E-12 |
| 29 | 0 | -1.7035E-05 | -1.313E-08 | 3.307E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.26 | mm | 0.049 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.26 | mm | 0.153 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 17.96 | mm | 0.0718 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 44.23 | mm | 0.177 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 34.36 | mm | 0.137 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 62.46 | mm | 0.25 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  number of surfaces.
