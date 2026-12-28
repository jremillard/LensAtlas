# Zoom lens, 8 elements, 4.75 to 22.85 mm, f/3.4 to 6.59

- lens: US9500841B2/example-3
- source: US9500841B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.75 to 22.85
- f_number: 3.4 to 6.59
- half_field_deg: 43.66 to 9.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens, and imaging apparatus incorporating
the same". It has 8 elements and 5 aspheric surfaces. The focal length is 4.75 to 22.85 mm at f/3.4
to 6.59, with a half field of 43.66 to 9.14 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 4.75 | 3.4 | 43.66 | 19.28 | 3.16 | 3.63 | 1.5 |
| 2 | 10.43 | 5.77 | 19.56 | 10.21 | 1.51 | 15.1 | 0.74 |
| 3 | 22.85 | 6.59 | 9.145 | 1 | 4.81 | 21.45 | 0.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -45.306 | 0.73 | 1.7432 / 49.34 | element 1, asphere |
| 2 | 6.787 | 2.14 | air | asphere |
| 3 | infinity | 7.5 | 1.83481 / 42.71 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 18.439 | 1.05 | 1.92286 / 18.9 | element 2 |
| 6 | 31.388 | d6 | air |  |
| 7 | infinity | 0.3 | air | stop |
| 8 | 7.369 | 2.31 | 1.497 / 81.61 | element 3, asphere |
| 9 | -16.14 | 0.2 | air | asphere |
| 10 | 7.301 | 2.12 | 1.51633 / 64.14 | element 4 |
| 11 | -29.616 | 0.65 | 1.883 / 40.76 | element 5 |
| 12 | 5.949 | 0.76 | air |  |
| 13 | 18.829 | 1.44 | 1.497 / 81.61 | element 6 |
| 14 | -11.625 | d14 | air |  |
| 15 | 49.027 | 0.5 | 1.51633 / 64.14 | element 7 |
| 16 | 7.28 | d16 | air |  |
| 17 | -30.321 | 1.37 | 1.58313 / 59.38 | element 8 |
| 18 | -6.5 | d18 | air | asphere |
| 19 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -1.45485E-04 | 2.2195E-06 | 0 |
| 2 | 0 | -5.53232E-04 | -2.78863E-06 | 0 |
| 8 | 0 | -2.34578E-04 | -1.46857E-06 | 0 |
| 9 | 0 | 2.72565E-04 | -1.13653E-06 | 3.48499E-08 |
| 18 | -4.76 | 6.2853E-04 | -2.04495E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.75 | mm | 0.019 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.66 deg, position 1 | 3.86 | mm | 0.0772 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 10.43 | mm | 0.0417 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.56 deg, position 2 | 3.86 | mm | 0.0772 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 22.85 | mm | 0.0914 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.145 deg, position 3 | 3.86 | mm | 0.0772 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, aspheric terms.
