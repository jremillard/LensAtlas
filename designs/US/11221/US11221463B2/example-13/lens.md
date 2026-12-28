# Zoom lens, 14 elements, 8.14 to 24.79 mm, f/4.08

- lens: US11221463B2/example-13
- source: US11221463B2
- example: Example 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.14 to 24.79
- f_number: 4.08
- half_field_deg: 55.77 to 25.29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 14 elements and 6 aspheric surfaces. The focal length is 8.14 to 24.79 mm at f/4.08,
with a half field of 55.77 to 25.29 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d9 | d19 |
|---|---|---|---|---|---|---|
| 1 | 8.14 | 4.08 | 55.77 | 25.37 | 25.81 | 1 |
| 2 | 14.21 | 4.08 | 39.135 | 7.91 | 14.08 | 14.95 |
| 3 | 24.79 | 4.08 | 25.29 | 0.3 | 5.6 | 37.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.989 | 2.4 | 1.7725 / 49.6 | element 1 |
| 2 | 18.795 | 2.2 | air |  |
| 3 | 19.677 | 2.5 | 1.7432 / 49.34 | element 2, asphere |
| 4 | 10.381 | 16.2 | air | asphere |
| 5 | -30.883 | 1.8 | 1.437 / 95.1 | element 3 |
| 6 | 40.724 | 5.33 | 1.90043 / 37.37 | element 4 |
| 7 | 13917.619 | d7 | air |  |
| 8 | 48.676 | 3.68 | 1.55332 / 71.68 | element 5, asphere |
| 9 | 4059.22 | d9 | air | asphere |
| 10 | infinity | 0.5 | air | stop |
| 11 | 15.485 | 6.28 | 1.55332 / 71.68 | element 6, asphere |
| 12 | -85.231 | 1.73 | air | asphere |
| 13 | 22.227 | 1.73 | 1.437 / 95.1 | element 7 |
| 14 | 81.222 | 1 | 1.816 / 46.62 | element 8 |
| 15 | 14.604 | 1 | air |  |
| 16 | 44.621 | 4.34 | 1.497 / 81.61 | element 9 |
| 17 | -9.129 | 0.9 | 1.816 / 46.62 | element 10 |
| 18 | 25.766 | 3.95 | 1.54072 / 47.23 | element 11 |
| 19 | -12.983 | d19 | air |  |
| 20 | -321.762 | 0.8 | 1.74339 / 40.17 | element 12 |
| 21 | 94.155 | 0.3 | air |  |
| 22 | 24.287 | 5 | 1.53775 / 74.7 | element 13 |
| 23 | -60.967 | 1 | air |  |
| 24 | -78.174 | 1 | 2.00357 / 29.02 | element 14 |
| 25 | -684.923 | 16.21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 4.16407E-05 | -1.33564E-07 | -1.67225E-10 | 3.17284E-13 |
| 4 | -0.788 | 7.15666E-05 | 5.64282E-08 | -3.46771E-09 | 8.19242E-12 |
| 8 | 0 | -5.61126E-06 | -2.72213E-07 | 6.46605E-10 | 0 |
| 9 | 0 | -4.01083E-06 | -2.79305E-07 | 8.0785E-10 | 0 |
| 11 | 0 | -1.14534E-05 | -2.35138E-08 | -1.98849E-11 | 0 |
| 12 | 0 | 1.91802E-05 | -5.17539E-08 | -6.42213E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.14 | mm | 0.0326 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 55.77 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 14.21 | mm | 0.0568 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 24.79 | mm | 0.0992 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
