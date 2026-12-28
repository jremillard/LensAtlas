# Zoom lens, 17 elements, 11.33 to 23.3 mm, f/4.08 to 4.12

- lens: US12393002B2/example-7
- source: US12393002B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.33 to 23.3
- f_number: 4.08 to 4.12
- half_field_deg: 62.32 to 41.78
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 17 elements and 4 aspheric surfaces. The focal length is 11.33 to 23.3 mm at
f/4.08 to 4.12, with a half field of 62.32 to 41.78 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d26 | d28 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 11.33 | 4.08 | 62.32 | 31.65 | 1.4 | 8.34 | 16.69 |
| 2 | 16.77 | 4.08 | 52.48 | 14.8 | 1.53 | 9.17 | 22.62 |
| 3 | 23.3 | 4.12 | 41.78 | 3.48 | 2.5 | 9.32 | 28.39 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.081 | 2.1 | 1.76385 / 48.5 | element 1 |
| 2 | 20.763 | 7.83 | air |  |
| 3 | 39.376 | 2.6 | 1.58313 / 59.4 | element 2, asphere |
| 4 | 19.086 | 12.09 | air | asphere |
| 5 | -149.535 | 1.3 | 1.497 / 81.5 | element 3 |
| 6 | 42.685 | 3.55 | air |  |
| 7 | -195.828 | 1.2 | 1.43875 / 94.7 | element 4 |
| 8 | 27.111 | 1.08 | air |  |
| 9 | 34.838 | 4.66 | 1.72047 / 34.7 | element 5 |
| 10 | -508.78 | d10 | air |  |
| 11 | infinity | 0.5 | air |  |
| 12 | 22.1 | 0.9 | 1.883 / 40.8 | element 6 |
| 13 | 13.09 | 5.48 | 1.51633 / 64.1 | element 7 |
| 14 | -22.254 | 1.47 | air |  |
| 15 | -21.928 | 0.7 | 1.83481 / 42.7 | element 8 |
| 16 | 20.583 | 3 | 2.00069 / 25.5 | element 9 |
| 17 | -124.353 | 1 | air |  |
| 18 | infinity | 2.22 | air | stop |
| 19 | 28.757 | 0.8 | 2.0509 / 26.9 | element 10 |
| 20 | 16.081 | 6.47 | 1.497 / 81.5 | element 11 |
| 21 | -17.564 | 0.8 | 1.755 / 52.3 | element 12 |
| 22 | 167.455 | 0.15 | air |  |
| 23 | 29.244 | 5.87 | 1.43875 / 94.7 | element 13 |
| 24 | -25.744 | 0.15 | air |  |
| 25 | 31.191 | 6.27 | 1.497 / 81.5 | element 14, asphere |
| 26 | -27.179 | d26 | air |  |
| 27 | 29.696 | 0.75 | 1.72916 / 54.7 | element 15 |
| 28 | 17.581 | d28 | air |  |
| 29 | -23.901 | 1.5 | 1.854 / 40.4 | element 16 |
| 30 | 280.595 | 0.26 | air | asphere |
| 31 | 36.229 | 2.49 | 1.72825 / 28.5 | element 17 |
| 32 | 118.225 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 7.28829E-05 | -3.12387E-07 | 1.01671E-09 | -2.11222E-12 | 2.79184E-15 | -1.84122E-18 |
| 4 | -0.55694 | 8.13645E-05 | -2.68703E-07 | -1.48487E-10 | 4.9439E-12 | -1.70106E-14 | 1.6871E-17 |
| 25 | 0 | -2.30258E-05 | -6.54896E-08 | 1.46618E-10 | -1.94958E-12 | 6.26213E-15 | 0 |
| 30 | 0 | 4.62125E-05 | 1.3724E-08 | 4.45799E-10 | -4.841E-12 | 1.52924E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.33 | mm | 0.0453 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.69 | mm | 0.0668 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 62.32 deg, position 1 | 18.57 | mm | 0.371 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 16.77 | mm | 0.0671 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 22.62 | mm | 0.0905 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 23.3 | mm | 0.0932 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 28.39 | mm | 0.114 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- The printed half angles of view (52.93/41.82/32.77 degrees) contradict the printed image heights
  and distortion; the half angles used here are those at which the traced chief ray reaches the
  printed image heights.
