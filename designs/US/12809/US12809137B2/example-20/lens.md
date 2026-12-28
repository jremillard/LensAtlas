# Zoom lens, 10 elements, 13.23 to 29.1 mm, f/5.1 to 7.51

- lens: US12809137B2/example-20
- source: US12809137B2
- example: Example 20, TABLE-US-00058 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 13.23 to 29.1
- f_number: 5.1 to 7.51
- half_field_deg: 51.7 to 26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 10 elements and 6 aspheric surfaces. The focal length is 13.23 to 29.1 mm
at f/5.1 to 7.51, with a half field of 51.7 to 26 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 13.23 | 5.1 | 51.7 | 27.02 | 0.05 | 4.97 | 7.45 | 10.36 |
| 2 | 19.62 | 6.29 | 37.4 | 16.79 | 0.09 | 3.82 | 12.08 | 15.36 |
| 3 | 29.1 | 7.51 | 26 | 6.8 | 0.25 | 1.78 | 2.08 | 34.66 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.0985 | 0.9998 | 1.77535 / 50.31 | element 1 |
| 2 | 14.2821 | 6.6926 | air |  |
| 3 | 117.5809 | 0.75 | 1.6516 / 58.54 | element 2 |
| 4 | 18.7159 | 3 | air |  |
| 5 | 406.9518 | 2.3872 | 1.66121 / 20.35 | element 3, asphere |
| 6 | -64.5994 | d6 | air | asphere |
| 7 | 46.8649 | 2.3694 | 1.77535 / 50.31 | element 4 |
| 8 | -63.0004 | 0.9947 | air |  |
| 9 | infinity | 3.3182 | air | stop |
| 10 | 21.1088 | 2.5098 | 1.497 / 81.54 | element 5 |
| 11 | -11.1502 | 0.7 | 1.95375 / 32.32 | element 6 |
| 12 | -27.9015 | 0.7557 | air |  |
| 13 | 34.3608 | 3.4384 | 1.54436 / 56.03 | element 7, asphere |
| 14 | -8.349 | d14 | air | asphere |
| 15 | -92.4971 | 0.875 | 1.64 / 60.08 | element 8 |
| 16 | 9.7688 | d16 | air |  |
| 17 | 214.9332 | 0.9998 | 1.54436 / 56.03 | element 9, asphere |
| 18 | 15.3397 | d18 | air | asphere |
| 19 | 36.6521 | 2.5458 | 1.48749 / 70.24 | element 10 |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -8.2147757E-06 | 6.8056375E-07 | -1.311076E-09 | -1.018562E-11 | 0 |
| 6 | 0 | -1.2315091E-05 | 6.8281505E-07 | -2.5455416E-09 | -6.1687528E-12 | 0 |
| 13 | 0 | -3.452626E-04 | -1.1789116E-05 | 5.1003799E-08 | -1.960588E-08 | 0 |
| 14 | 0 | 3.2304968E-04 | -1.5594896E-05 | 1.1877028E-07 | -8.3499544E-09 | 0 |
| 17 | 0 | 2.2672203E-04 | 4.4082312E-06 | -5.6236586E-07 | 1.0692935E-08 | -1.39564E-14 |
| 18 | 0 | -4.8793273E-06 | 5.6498262E-06 | -4.1816205E-07 | 6.6632442E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.23 | mm | 0.0529 | printed | TABLE-US-00058 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.36 | mm | 0.0414 | printed | TABLE-US-00058 or the text next to it |
| f_2 | focal length | position 2 | 19.62 | mm | 0.0785 | printed | TABLE-US-00058 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.36 | mm | 0.0614 | printed | TABLE-US-00058 or the text next to it |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | TABLE-US-00058 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 34.66 | mm | 0.139 | printed | TABLE-US-00058 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- The asphere table prints only one A12 value (-1.39564E-14) for surfaces 17 and 18; it is given to
  surface 17. Which surface it belongs to cannot be told from the text.
