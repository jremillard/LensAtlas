# Zoom lens, 12 elements, 15.45 to 67.9 mm, f/3.93 to 7.31

- lens: US11269165B2/example-5
- source: US11269165B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.45 to 67.9
- f_number: 3.93 to 7.31
- half_field_deg: 42.4 to 11.37
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and imaging apparatus having the
same". It has 12 elements and 3 aspheric surfaces. The focal length is 15.45 to 67.9 mm at f/3.93 to
7.31, with a half field of 42.4 to 11.37 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d8 | d14 | d17 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 15.45 | 3.93 | 42.4 | 0.44 | 14.34 | 3.19 | 2.5 | 4.98 | 0.8 | 12.4 |
| 2 | 37.46 | 5.64 | 20.02 | 13.26 | 4.04 | 1.31 | 1.86 | 7.5 | 5.11 | 22.39 |
| 3 | 67.9 | 7.31 | 11.37 | 23.04 | 0.8 | 1.14 | 1.39 | 8.14 | 21.73 | 24.51 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.906 | 4.05 | 1.59282 / 68.6 | element 1 |
| 2 | 178.294 | d2 | air |  |
| 3 | 68.64 | 0.8 | 2.0509 / 26.9 | element 2 |
| 4 | 11.645 | 5.22 | air |  |
| 5 | -30.797 | 0.7 | 1.497 / 81.5 | element 3 |
| 6 | 19.833 | 0.79 | air |  |
| 7 | 19.686 | 2.89 | 1.92286 / 20.9 | element 4 |
| 8 | 143.641 | d8 | air |  |
| 9 | 23.677 | 1.61 | 2.0509 / 26.9 | element 5 |
| 10 | -230.793 | 1.89 | air |  |
| 11 | 19.523 | 2.47 | 1.618 / 63.3 | element 6 |
| 12 | -19.345 | 0.5 | 2.00069 / 25.5 | element 7 |
| 13 | 25.424 | 2.23 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 15.087 | 0.5 | 1.83481 / 42.7 | element 8 |
| 16 | 7.584 | 4.64 | 1.61881 / 63.9 | element 9 |
| 17 | -16.097 | d17 | air | asphere |
| 18 | -110.079 | 0.5 | 1.6134 / 44.3 | element 10 |
| 19 | 14.834 | d19 | air |  |
| 20 | -54.976 | 1.5 | 1.5311 / 55.9 | element 11, asphere |
| 21 | -2568.724 | d21 | air | asphere |
| 22 | 45.139 | 2.32 | 1.963 / 24.1 | element 12 |
| 23 | 176.222 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 17 | 0 | 1.15592E-04 | -1.12329E-06 | 7.29338E-08 | -3.97268E-09 | 5.47289E-11 |
| 20 | 0 | 5.14039E-05 | -2.27979E-06 | 6.14878E-08 | -1.24789E-09 | 1.03195E-11 |
| 21 | 0 | 1.46631E-05 | -1.60734E-06 | 3.2865E-08 | -5.34487E-10 | 3.62883E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.45 | mm | 0.0618 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.4 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.4 deg, position 1 | 12.56 | mm | 0.251 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 37.46 | mm | 0.15 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 22.39 | mm | 0.0896 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.02 deg, position 2 | 13.65 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 24.51 | mm | 0.098 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.37 deg, position 3 | 13.65 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
