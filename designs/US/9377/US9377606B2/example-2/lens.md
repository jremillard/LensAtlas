# Zoom lens, 14 elements, 11.3 to 17.46 mm, f/4.64 to 5.69

- lens: US9377606B2/example-2
- source: US9377606B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.3 to 17.46
- f_number: 4.64 to 5.69
- half_field_deg: 50.34 to 37.98
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup device including
the same". It has 14 elements and 2 aspheric surfaces. The focal length is 11.3 to 17.46 mm at
f/4.64 to 5.69, with a half field of 50.34 to 37.98 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d26 |
|---|---|---|---|---|---|
| 1 | 11.3 | 4.64 | 50.34 | 14.37 | 35 |
| 2 | 15.06 | 5.28 | 42.15 | 5.35 | 42.24 |
| 3 | 17.46 | 5.69 | 37.98 | 1.62 | 46.86 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.024 | 2 | 1.51633 / 64.1 | element 1 |
| 2 | 19.596 | 0.07 | air |  |
| 3 | 19.534 | 2.2 | 1.52996 / 55.8 | element 2 |
| 4 | 12.851 | 15 | air | asphere |
| 5 | 36.072 | 0.9 | 1.83481 / 42.7 | element 3 |
| 6 | 10.799 | 5.36 | air |  |
| 7 | -18.784 | 0.8 | 1.59522 / 67.7 | element 4 |
| 8 | -77.361 | 0.15 | air |  |
| 9 | 30.49 | 3.06 | 1.72047 / 34.7 | element 5 |
| 10 | -43.008 | d10 | air |  |
| 11 | -46.868 | 1.05 | 1.48749 / 70.2 | element 6 |
| 12 | -28.621 | 1.55 | air |  |
| 13 | 22.743 | 0.8 | 1.83481 / 42.7 | element 7 |
| 14 | 9.162 | 3.16 | 1.54814 / 45.8 | element 8 |
| 15 | -29.837 | 2.05 | air |  |
| 16 | infinity | 3.38 | air | stop |
| 17 | -16.362 | 0.8 | 1.91082 / 35.3 | element 9 |
| 18 | 15.294 | 2.91 | 1.72151 / 29.2 | element 10 |
| 19 | -21.362 | 0.19 | air |  |
| 20 | 22.594 | 3.25 | 1.497 / 81.5 | element 11 |
| 21 | -15.93 | 1.3 | air |  |
| 22 | 84.915 | 0.8 | 1.91082 / 35.3 | element 12 |
| 23 | 29.661 | 3.57 | air |  |
| 24 | 146.421 | 0.9 | 1.91082 / 35.3 | element 13 |
| 25 | 12.713 | 6.08 | 1.58313 / 59.4 | element 14 |
| 26 | -21.551 | d26 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -0.475949 | -2.14159E-05 | -6.6061E-08 | -2.73069E-10 | 1.0312E-12 | -4.58549E-15 |
| 26 | 0 | 6.77849E-06 | -2.381E-07 | 6.64682E-09 | -1.14977E-10 | 6.72515E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.3 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35 | mm | 0.14 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 50.34 deg, position 1 | 13.63 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 15.06 | mm | 0.0602 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 42.24 | mm | 0.169 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 42.15 deg, position 2 | 13.63 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 17.46 | mm | 0.0698 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 46.86 | mm | 0.187 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 37.98 deg, position 3 | 13.63 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, aspheric
  terms.
