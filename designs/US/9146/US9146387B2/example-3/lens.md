# Zoom lens, 13 elements, 2.57 to 128 mm, f/1.85 to 5

- lens: US9146387B2/example-3
- source: US9146387B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.57 to 128
- f_number: 1.85 to 5
- half_field_deg: 38.2 to 1.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup device including
the same". It has 13 elements and 3 aspheric surfaces. The focal length is 2.57 to 128 mm at f/1.85
to 5, with a half field of 38.2 to 1.02 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d15 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.57 | 1.85 | 38.2 | 0.6 | 38.4 | 14.63 | 5.66 | 5.09 |
| 2 | 45.55 | 4.62 | 2.83 | 34.56 | 2.53 | 5.28 | 8.18 | 14.32 |
| 3 | 128 | 5 | 1.02 | 39.25 | 1.26 | 1.5 | 16.46 | 6.52 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.884 | 1.5 | 1.84666 / 23.9 | element 1 |
| 2 | 47.617 | 5.23 | 1.497 / 81.5 | element 2 |
| 3 | 1093.952 | 0.15 | air |  |
| 4 | 47.934 | 4.17 | 1.497 / 81.5 | element 3 |
| 5 | 430.541 | 0.15 | air |  |
| 6 | 42.351 | 2.31 | 1.83481 / 42.7 | element 4 |
| 7 | 79.392 | d7 | air |  |
| 8 | 72.341 | 0.6 | 2.001 / 29.1 | element 5 |
| 9 | 7.229 | 3.91 | air |  |
| 10 | -21.513 | 0.5 | 1.883 / 40.8 | element 6 |
| 11 | 31.807 | 0.34 | air |  |
| 12 | 17.136 | 2 | 2.10205 / 16.8 | element 7 |
| 13 | -48.77 | 0.5 | 2.001 / 29.1 | element 8 |
| 14 | 58.817 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 12.491 | 2.91 | 1.58313 / 59.4 | element 9, asphere |
| 17 | 4585.482 | 5.47 | air | asphere |
| 18 | 39.759 | 0.6 | 2.001 / 29.1 | element 10 |
| 19 | 12.083 | 0.35 | air |  |
| 20 | 17.757 | 2.7 | 1.59522 / 67.7 | element 11 |
| 21 | -61.519 | d21 | air |  |
| 22 | 16.12 | 3.12 | 1.59201 / 67 | element 12, asphere |
| 23 | -19.039 | 0.5 | 1.92286 / 18.9 | element 13 |
| 24 | -28.276 | d24 | air |  |
| 25 | infinity | 1.85 | 1.51633 / 64.1 |  |
| 26 | infinity | 3.91 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | -0.699625 | 3.89767E-06 | 3.50418E-07 | -9.73835E-09 |
| 17 | -7457500 | 2.74544E-05 | 3.27957E-09 | -7.76768E-09 |
| 22 | -0.854658 | -2.48572E-06 | 6.34107E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.57 | mm | 0.0103 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.21 | mm | 0.0408 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 45.55 | mm | 0.182 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 19.45 | mm | 0.0778 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 128 | mm | 0.512 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 11.65 | mm | 0.064 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, aspheric
  terms.
- Surface 22 A4 is printed as -2.48572e-066; it is read as -2.48572e-006.
