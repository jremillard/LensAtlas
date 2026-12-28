# Zoom lens, 10 elements, 5.2 to 29.75 mm, f/3.1 to 5.9

- lens: US7911708B2/example-5
- source: US7911708B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.2 to 29.75
- f_number: 3.1 to 5.9
- half_field_deg: 39.35 to 7.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens and optical apparatus and method for
manufacturing thereof". It has 10 elements and 4 aspheric surfaces. The focal length is 5.2 to 29.75
mm at f/3.1 to 5.9, with a half field of 39.35 to 7.68 degrees. The table gives 3 positions.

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
| 1 | 5.2 | 3.1 | 39.35 | 0.7281 | 8.17997 | 2.87007 | 3.1377 |
| 2 | 15 | 4.5 | 14.78 | 12.20929 | 2.36105 | 1.52418 | 10.14586 |
| 3 | 29.75 | 5.9 | 7.68 | 21.07791 | 1.11642 | 9.47367 | 9.82036 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.9332 | 0.8 | 1.90366 / 31.31 | element 1 |
| 2 | 15.6096 | 3.4 | 1.603 / 65.47 | element 2 |
| 3 | 132.9284 | d3 | air |  |
| 4 | 21.5411 | 0.7 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 4.8 | 3 | air |  |
| 6 | -6.6897 | 0.6 | 1.755 / 52.29 | element 4 |
| 7 | 17.5831 | 0.3 | air |  |
| 8 | 7.1922 | 1.4 | 1.82114 / 24.06 | element 5 |
| 9 | 148.9436 | d9 | air | asphere |
| 10 | infinity | 0.3 | air | stop |
| 11 | 5.2502 | 1.5 | 1.76802 / 49.23 | element 6, asphere |
| 12 | 12.4615 | 0.1 | air |  |
| 13 | 6.7844 | 0.8 | 2.00069 / 25.46 | element 7 |
| 14 | 3.2207 | 2.9 | 1.6172 / 54 | element 8 |
| 15 | -20.3248 | 0.3 | air | asphere |
| 16 | infinity | 0.7 | air |  |
| 17 | 13.8399 | 0.6 | 1.883 / 40.77 | element 9 |
| 18 | 6.8992 | d18 | air |  |
| 19 | 11.2782 | 1.1 | 1.5168 / 64.12 | element 10 |
| 20 | 35.2359 | d20 | air |  |
| 21 | infinity | 0.8 | 1.5168 / 64.12 |  |
| 22 | infinity | 0.5 | air |  |
| 23 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 24 | infinity | 0.702422 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 13.5658 | 2.5283E-04 | -2.7878E-06 | 0 | 0 |
| 9 | -100 | 9.908E-04 | 5.5015E-05 | -5.4492E-06 | 2.5552E-07 |
| 11 | -0.4153 | 6.8233E-05 | 1.6396E-05 | 0 | 0 |
| 15 | -100 | 2.6235E-04 | 1.6656E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.70245 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 15 | mm | 0.06 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.70246 | mm | 0.0075 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 29.75 | mm | 0.119 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.70243 | mm | 0.0149 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
