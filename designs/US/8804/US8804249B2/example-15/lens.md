# Zoom lens, 9 elements, 5.06 to 19.43 mm, f/2 to 3.13

- lens: US8804249B2/example-15
- source: US8804249B2
- example: Example 15, TABLE-US-00015 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 19.43
- f_number: 2 to 3.13
- half_field_deg: 38.07 to 11.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 9 elements and 4 aspheric surfaces. The focal length is 5.06 to 19.43 mm at f/2 to
3.13, with a half field of 38.07 to 11.06 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d8 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 2 | 38.07 | 0.3 | 18.48 | 2 | 4.59 | 2.18 |
| 2 | 9.82 | 2.31 | 21.72 | 5.3 | 7.11 | 3.14 | 4.82 | 4.22 |
| 3 | 19.43 | 3.13 | 11.065 | 9.32 | 1.44 | 10.49 | 2.8 | 3.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.721 | 2.1 | 1.497 / 81.54 | element 1 |
| 2 | -124.956 | d2 | air |  |
| 3 | 1203.804 | 0.4 | 1.883 / 40.76 | element 2 |
| 4 | 7.349 | 3.1 | air |  |
| 5 | -19.235 | 0.4 | 1.883 / 40.76 | element 3 |
| 6 | 299.582 | 0.2 | air |  |
| 7 | 22.22 | 1.45 | 1.92286 / 18.9 | element 4 |
| 8 | -69.837 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 9 | 2.3 | 1.58313 / 59.38 | element 5, asphere |
| 11 | -15.837 | 0.2 | air | asphere |
| 12 | 6.5 | 2 | 1.883 / 40.76 | element 6 |
| 13 | 146.23 | 0.4 | 1.8081 / 22.76 | element 7 |
| 14 | 4.124 | d14 | air |  |
| 15 | -10.683 | 0.4 | 1.497 / 81.54 | element 8, asphere |
| 16 | -288.659 | d16 | air |  |
| 17 | 7.732 | 2.3 | 1.52542 / 55.78 | element 9, asphere |
| 18 | -32.661 | d18 | air |  |
| 19 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -3.04097E-04 | 2.44348E-06 | -3.88587E-07 |
| 11 | 0 | 5.83875E-05 | 2.41183E-06 | -3.46382E-07 |
| 15 | 0 | 2.16233E-04 | -6.69265E-06 | 3.07916E-07 |
| 17 | 0 | -4.34037E-04 | 1.05542E-06 | -6.59403E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | TABLE-US-00015 or the text next to it |
| f_2 | focal length | position 2 | 9.82 | mm | 0.0393 | printed | TABLE-US-00015 or the text next to it |
| f_3 | focal length | position 3 | 19.43 | mm | 0.0777 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
