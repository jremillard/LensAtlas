# Zoom lens, 8 elements, 5.13 to 34.37 mm, f/2.88 to 5.37

- lens: US7872808B2/embodiment-3
- source: US7872808B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.13 to 34.37
- f_number: 2.88 to 5.37
- half_field_deg: 37.03 to 6.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera including the
same". It has 8 elements and 9 aspheric surfaces. The focal length is 5.13 to 34.37 mm at f/2.88 to
5.37, with a half field of 37.03 to 6.42 degrees. The table gives 3 positions.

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
| 1 | 5.13 | 2.88 | 37.03 | 0.66 | 22.84 | 8.12 | 1.3 | 0.976998 |
| 2 | 15.36 | 4.06 | 14.14 | 12.38 | 6.68 | 11.25 | 4.81 | 0.995853 |
| 3 | 34.37 | 5.37 | 6.42 | 25.04 | 1.5 | 16.4 | 7.38 | 1.05068 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 160.365 | 2.42 | 1.8352 / 53 | element 1 |
| 2 | -51.2 | 0.05 | 1.62524 / 25.2 | element 2 |
| 3 | -101.718 | d3 | air | asphere |
| 4 | 53.35 | 0.8 | 2.1625 / 34.8 | element 3, asphere |
| 5 | 6.669 | 1.92 | air | asphere |
| 6 | 11.071 | 1.93 | 2.2326 / 16.9 | element 4, asphere |
| 7 | 18.885 | d7 | air | asphere |
| 8 | infinity | -0.6 | air | stop |
| 9 | 5.993 | 1.74 | 1.56907 / 71.3 | element 5, asphere |
| 10 | -27.258 | 0.1 | air | asphere |
| 11 | 4.547 | 1.03 | 1.497 / 81.5 | element 6 |
| 12 | 6 | 0.5 | 1.84666 / 23.8 | element 7 |
| 13 | 3.454 | d13 | air |  |
| 14 | 14.374 | 1.6 | 1.864 / 40.6 | element 8, asphere |
| 15 | 31.531 | d15 | air | asphere |
| 16 | infinity | 1 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -14.8416 | 3.0275E-06 | -2.03458E-08 | 2.50782E-10 | -1.54032E-12 |
| 4 | 0 | 1.58639E-05 | -9.08843E-07 | -3.68035E-09 | 5.08614E-12 |
| 5 | -0.107694 | -2.55917E-04 | 7.05217E-06 | 3.60471E-08 | -7.80864E-09 |
| 6 | 0 | -3.76209E-04 | 5.73616E-06 | 5.14023E-08 | -1.63039E-09 |
| 7 | 0 | -3.67155E-04 | 2.20449E-06 | 7.67983E-08 | -1.71934E-09 |
| 9 | 0.381628 | -6.15598E-04 | -1.32764E-05 | -5.92384E-07 | 0 |
| 10 | -16.2077 | 1.38585E-04 | -1.38644E-06 | 0 | 0 |
| 14 | -6.17633 | -3.39938E-04 | -2.91859E-06 | -1.2131E-08 | -2.71496E-09 |
| 15 | 0 | -7.3284E-04 | 2.24396E-06 | -1.2451E-08 | -2.64574E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 15.36 | mm | 0.0614 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 34.37 | mm | 0.137 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, aspheric
  terms.
