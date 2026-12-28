# Zoom lens, 10 elements, 5.2 to 29.75 mm, f/3 to 6.1

- lens: US7911708B2/example-10
- source: US7911708B2
- example: Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.2 to 29.75
- f_number: 3 to 6.1
- half_field_deg: 39.32 to 7.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens and optical apparatus and method for
manufacturing thereof". It has 10 elements and 4 aspheric surfaces. The focal length is 5.2 to 29.75
mm at f/3 to 6.1, with a half field of 39.32 to 7.54 degrees. The table gives 3 positions.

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
| 1 | 5.2 | 3 | 39.32 | 0.59589 | 8.5553 | 2.23474 | 3.70791 |
| 2 | 15 | 4.4 | 14.68 | 11.48771 | 2.69871 | 0.85659 | 10.12128 |
| 3 | 29.75 | 6.1 | 7.54 | 18.95438 | 1.0006 | 4.6716 | 12.07483 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.5789 | 0.8 | 1.92286 / 20.88 | element 1 |
| 2 | 17.2074 | 3.4 | 1.754999 / 52.32 | element 2 |
| 3 | 76.8562 | d3 | air |  |
| 4 | 21.0921 | 0.7 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 4.8 | 3 | air |  |
| 6 | -7.5984 | 0.6 | 1.755 / 52.29 | element 4 |
| 7 | 16.2867 | 0.3 | air |  |
| 8 | 6.106 | 1.4 | 1.82114 / 24.06 | element 5 |
| 9 | 24.9329 | d9 | air | asphere |
| 10 | infinity | 0.3 | air | stop |
| 11 | 5.3286 | 1.5 | 1.76802 / 49.23 | element 6, asphere |
| 12 | 13.9187 | 0.1 | air |  |
| 13 | 6.5274 | 0.8 | 1.90366 / 31.31 | element 7 |
| 14 | 2.8407 | 2.9 | 1.59201 / 67.05 | element 8 |
| 15 | -19.07 | 0.3 | air | asphere |
| 16 | infinity | 0.7 | air |  |
| 17 | 17.8368 | 0.6 | 1.883 / 40.77 | element 9 |
| 18 | 7.3901 | d18 | air |  |
| 19 | 23.7123 | 1.1 | 1.5168 / 64.12 | element 10 |
| 20 | -45.6751 | d20 | air |  |
| 21 | infinity | 0.8 | 1.5168 / 64.12 |  |
| 22 | infinity | 0.5 | air |  |
| 23 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 24 | infinity | 0.406302 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 11.3059 | 2.7867E-04 | -3.5879E-06 | 0 | 0 |
| 9 | -100 | 2.0619E-03 | 3.6937E-05 | -6.4402E-06 | 3.2643E-07 |
| 11 | -1.1345 | 6.8349E-04 | 1.9582E-05 | 0 | 0 |
| 15 | -100 | -1.4616E-04 | 9.3839E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.40631 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 15 | mm | 0.06 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.40631 | mm | 0.0075 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 29.75 | mm | 0.119 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.40631 | mm | 0.0149 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
