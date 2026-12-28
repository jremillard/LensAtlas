# Zoom lens, 13 elements, 2.39 to 133.15 mm, f/1.85 to 5

- lens: US9146387B2/example-7
- source: US9146387B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.39 to 133.15
- f_number: 1.85 to 5
- half_field_deg: 43.3 to 0.98
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup device including
the same". It has 13 elements and 3 aspheric surfaces. The focal length is 2.39 to 133.15 mm at
f/1.85 to 5, with a half field of 43.3 to 0.98 degrees. The table gives 3 positions.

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
| 1 | 2.39 | 1.85 | 43.3 | 0.65 | 39.13 | 15 | 9.45 | 3.89 |
| 2 | 46.91 | 4.62 | 2.74 | 35.77 | 5 | 2.7 | 8.44 | 16.23 |
| 3 | 133.15 | 5 | 0.98 | 40.55 | 1.26 | 1.5 | 16.09 | 8.72 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.193 | 1.5 | 1.84666 / 23.9 | element 1 |
| 2 | 47.145 | 5.01 | 1.497 / 81.5 | element 2 |
| 3 | 466.519 | 0.15 | air |  |
| 4 | 55.476 | 3.76 | 1.497 / 81.5 | element 3 |
| 5 | 459.47 | 0.15 | air |  |
| 6 | 41.653 | 3.07 | 1.83481 / 42.7 | element 4 |
| 7 | 96.217 | d7 | air |  |
| 8 | 84.395 | 0.6 | 2.001 / 29.1 | element 5 |
| 9 | 7.023 | 4.45 | air |  |
| 10 | -21.404 | 0.5 | 1.883 / 40.8 | element 6 |
| 11 | 33.648 | 0.1 | air |  |
| 12 | 15.831 | 2.2 | 2.10205 / 16.8 | element 7 |
| 13 | -37.876 | 0.5 | 2.001 / 29.1 | element 8 |
| 14 | 35.177 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 11.403 | 3.27 | 1.58313 / 59.4 | element 9, asphere |
| 17 | -226.293 | 3.74 | air | asphere |
| 18 | 36.772 | 0.6 | 2.001 / 29.1 | element 10 |
| 19 | 10.85 | 0.31 | air |  |
| 20 | 14.438 | 2.6 | 1.51823 / 58.9 | element 11 |
| 21 | -53.321 | d21 | air |  |
| 22 | 16.791 | 2.69 | 1.59201 / 67 | element 12, asphere |
| 23 | -18.601 | 0.5 | 1.92286 / 18.9 | element 13 |
| 24 | -28.368 | d24 | air |  |
| 25 | infinity | 1.85 | 1.51633 / 64.1 |  |
| 26 | infinity | 3.91 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | -0.242653 | 6.79112E-06 | -7.29594E-07 | 4.29583E-08 |
| 17 | 1255.26 | 8.88002E-05 | -8.15432E-07 | 6.31836E-08 |
| 22 | 1.87751 | -7.18742E-05 | -4.58043E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.39 | mm | 0.00956 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.02 | mm | 0.0361 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 46.91 | mm | 0.188 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 21.36 | mm | 0.0854 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 133.15 | mm | 0.533 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 13.85 | mm | 0.0666 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
