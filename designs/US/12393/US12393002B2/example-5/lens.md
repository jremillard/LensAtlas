# Zoom lens, 17 elements, 11.33 to 23.3 mm, f/4.08 to 4.12

- lens: US12393002B2/example-5
- source: US12393002B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.33 to 23.3
- f_number: 4.08 to 4.12
- half_field_deg: 62.35 to 42.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 17 elements and 4 aspheric surfaces. The focal length is 11.33 to 23.3 mm at
f/4.08 to 4.12, with a half field of 62.35 to 42.62 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d10 | d26 | d28 | d30 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 11.33 | 4.08 | 62.35 | 31.31 | 1.4 | 9.65 | 1.34 | 14.83 |
| 2 | 17.14 | 4.08 | 52.41 | 14.87 | 2.08 | 8.97 | 12.44 | 12.87 |
| 3 | 23.3 | 4.12 | 42.62 | 6.22 | 2.59 | 8.46 | 23.09 | 11.38 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.538 | 2.1 | 1.76385 / 48.5 | element 1 |
| 2 | 21.514 | 6.8 | air |  |
| 3 | 41.518 | 2.6 | 1.58313 / 59.4 | element 2, asphere |
| 4 | 19.615 | 11.68 | air | asphere |
| 5 | -272.695 | 1.3 | 1.497 / 81.5 | element 3 |
| 6 | 37.773 | 3.45 | air |  |
| 7 | -13097.059 | 1.2 | 1.43875 / 94.7 | element 4 |
| 8 | 26.973 | 3.42 | air |  |
| 9 | 32.744 | 4.4 | 1.72047 / 34.7 | element 5 |
| 10 | 377.895 | d10 | air |  |
| 11 | infinity | 0.5 | air |  |
| 12 | 22.168 | 0.9 | 1.883 / 40.8 | element 6 |
| 13 | 13.223 | 6.36 | 1.51633 / 64.1 | element 7 |
| 14 | -23.367 | 1.6 | air |  |
| 15 | -20.976 | 0.7 | 1.83481 / 42.7 | element 8 |
| 16 | 23.672 | 2.79 | 2.00069 / 25.5 | element 9 |
| 17 | -426.85 | 1 | air |  |
| 18 | infinity | 1.95 | air | stop |
| 19 | 28.067 | 0.8 | 2.0509 / 26.9 | element 10 |
| 20 | 18.874 | 4.3 | 1.497 / 81.5 | element 11 |
| 21 | -68.734 | 0.8 | 1.755 / 52.3 | element 12 |
| 22 | 41.203 | 0.15 | air |  |
| 23 | 23.795 | 5.71 | 1.43875 / 94.7 | element 13 |
| 24 | -30.878 | 0.15 | air |  |
| 25 | 26.669 | 6.09 | 1.497 / 81.5 | element 14, asphere |
| 26 | -31.98 | d26 | air |  |
| 27 | 43.537 | 0.75 | 1.72916 / 54.7 | element 15 |
| 28 | 23.468 | d28 | air |  |
| 29 | -22.555 | 1.5 | 1.854 / 40.4 | element 16 |
| 30 | -92.996 | d30 | air | asphere |
| 31 | 167.684 | 5.58 | 1.497 / 81.5 | element 17 |
| 32 | -64.072 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 6.47302E-05 | -2.29202E-07 | 5.86104E-10 | -1.05964E-12 | 1.37744E-15 | -8.86881E-19 |
| 4 | -0.750843 | 7.46936E-05 | -1.827E-07 | -2.68916E-10 | 2.54737E-12 | -5.55262E-15 | 3.33412E-18 |
| 25 | 0 | -2.23064E-05 | -6.28235E-08 | 7.24431E-11 | -1.42742E-12 | -7.58488E-16 | 0 |
| 30 | 0 | 3.94581E-05 | 6.47504E-08 | -2.02428E-10 | 4.2981E-14 | 3.69126E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.33 | mm | 0.0453 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.83 | mm | 0.0593 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 62.35 deg, position 1 | 18.57 | mm | 0.371 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 17.14 | mm | 0.0686 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 12.87 | mm | 0.0515 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 23.3 | mm | 0.0932 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 11.38 | mm | 0.0455 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- The printed half angles of view (50.56/47.28/32.77 degrees) contradict the printed image heights
  and distortion; the half angles used here are those at which the traced chief ray reaches the
  printed image heights.
