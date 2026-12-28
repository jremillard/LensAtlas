# Zoom lens, 10 elements, 6.76 to 24.77 mm, f/2.88 to 4.12

- lens: US11789247B2/example-9
- source: US11789247B2
- example: Numerical Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.76 to 24.77
- f_number: 2.88 to 4.12
- half_field_deg: 43.79 to 17.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
10 elements and 5 aspheric surfaces. The focal length is 6.76 to 24.77 mm at f/2.88 to 4.12, with a
half field of 43.79 to 17.67 degrees. The table gives 3 positions.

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
| 1 | 6.76 | 2.88 | 43.79 | 22.2 | 1.7 | 3.51 | 4.91 | 1.13 |
| 2 | 11.73 | 3.5 | 32.45 | 10.36 | 5.16 | 5.77 | 3.36 | 2.68 |
| 3 | 24.77 | 4.12 | 17.67 | 2 | 11.47 | 12.26 | 0.5 | 5.55 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.185 | 1.2 | 1.75501 / 51.2 | element 1, asphere |
| 2 | 9.263 | 6.91 | air | asphere |
| 3 | -17.67 | 0.75 | 1.497 / 81.5 | element 2 |
| 4 | -1924.189 | 0.1 | air |  |
| 5 | 33.538 | 1.54 | 1.92286 / 18.9 | element 3 |
| 6 | 168.462 | d6 | air |  |
| 7 | 10.994 | 3.17 | 1.6935 / 53.2 | element 4, asphere |
| 8 | -237.615 | 1.02 | air | asphere |
| 9 | infinity | 1.56 | air | stop |
| 10 | 31.539 | 0.55 | 1.95375 / 32.3 | element 5 |
| 11 | 7.623 | 4.03 | 1.497 / 81.5 | element 6 |
| 12 | -82.016 | 0.1 | air |  |
| 13 | 24.898 | 2.2 | 1.497 / 81.5 | element 7 |
| 14 | -24.594 | d14 | air |  |
| 15 | 92.58 | 0.5 | 1.61881 / 63.9 | element 8 |
| 16 | 11.725 | d16 | air | asphere |
| 17 | 36.695 | 3.13 | 1.6968 / 55.5 | element 9 |
| 18 | -22.404 | d18 | air |  |
| 19 | -62.805 | 0.8 | 1.755 / 52.3 | element 10 |
| 20 | 64.121 | d20 | air |  |
| 21 | infinity | 0.59 | 1.51633 / 64.1 |  |
| 22 | infinity | 0.71 | air |  |
| 23 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 24 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 3.82471E-05 | -2.56926E-08 | 7.70515E-10 | -1.19234E-11 | 4.41561E-14 |
| 2 | 0 | -2.87142E-05 | 8.39916E-08 | -1.68491E-08 | 4.42451E-10 | -4.88987E-12 |
| 7 | 0 | -5.2043E-05 | -8.68508E-08 | -1.21062E-10 | -3.51842E-11 | 0 |
| 8 | 0 | 6.36395E-05 | -4.627E-08 | -2.98057E-09 | 2.12547E-11 | 0 |
| 16 | 0 | 8.85292E-05 | 1.0915E-06 | -4.00734E-07 | 3.66866E-08 | -1.17006E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.76 | mm | 0.027 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.76 | mm | 0.015 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.79 deg, position 1 | 6.48 | mm | 0.13 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 11.73 | mm | 0.0469 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.31 | mm | 0.0212 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 32.45 deg, position 2 | 7.46 | mm | 0.149 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 24.77 | mm | 0.0991 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.17 | mm | 0.0327 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.67 deg, position 3 | 7.89 | mm | 0.158 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 5.57021), `ih_2` (calculated 7.07011): the printed height
  is that without distortion.
