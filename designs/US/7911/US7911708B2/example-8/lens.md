# Zoom lens, 10 elements, 5.2 to 29.75 mm, f/3 to 5.7

- lens: US7911708B2/example-8
- source: US7911708B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.2 to 29.75
- f_number: 3 to 5.7
- half_field_deg: 39.32 to 7.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens and optical apparatus and method for
manufacturing thereof". It has 10 elements and 4 aspheric surfaces. The focal length is 5.2 to 29.75
mm at f/3 to 5.7, with a half field of 39.32 to 7.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 5.2 | 3 | 39.32 | 2.1379 | 7.18427 | 3.36244 | 2.79157 |
| 2 | 15 | 4.4 | 14.53 | 14.42833 | 1.67597 | 2.2901 | 10.64603 |
| 3 | 29.75 | 5.7 | 7.5 | 24.00163 | 0.43506 | 13.14988 | 8.11865 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.6412 | 0.8 | 2.00069 / 25.46 | element 1 |
| 2 | 28.2157 | 3 | 1.6968 / 55.52 | element 2 |
| 3 | -248.3988 | d3 | air |  |
| 4 | 20.3283 | 0.7 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 4.7773 | 3 | air |  |
| 6 | -7.1182 | 0.6 | 1.755 / 52.29 | element 4 |
| 7 | 15.3756 | 0.3 | air |  |
| 8 | 8.776 | 1.4 | 1.82114 / 24.06 | element 5 |
| 9 | -67.1622 | d9 | air | asphere |
| 10 | infinity | 0.3 | air | stop |
| 11 | 4.3306 | 1.5 | 1.76802 / 49.23 | element 6, asphere |
| 12 | 8.1228 | 0.1 | air |  |
| 13 | 6.787 | 0.8 | 1.90366 / 31.31 | element 7 |
| 14 | 2.6931 | 2.9 | 1.59201 / 67.05 | element 8 |
| 15 | -17.9542 | 0.3 | air | asphere |
| 16 | infinity | 0.7 | air |  |
| 17 | 18.1191 | 0.6 | 1.883 / 40.77 | element 9 |
| 18 | 10.8949 | d18 | air |  |
| 19 | 15.5342 | 1.1 | 1.5168 / 64.12 | element 10 |
| 20 | 31.5412 | d20 | air |  |
| 21 | infinity | 0.8 | 1.5168 / 64.12 |  |
| 22 | infinity | 0.5 | air |  |
| 23 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 24 | infinity | 0.406242 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 8.7918 | 8.1582E-05 | -2.4302E-06 | 0 | 0 |
| 9 | -100 | 4.6861E-04 | 2.2519E-05 | -1.7099E-06 | 9.8852E-08 |
| 11 | -0.1603 | -2.5183E-04 | 4.9179E-06 | 0 | 0 |
| 15 | -49.4719 | 7.7657E-04 | 1.289E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.40633 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 15 | mm | 0.06 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.40633 | mm | 0.0075 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 29.75 | mm | 0.119 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.40633 | mm | 0.0149 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
