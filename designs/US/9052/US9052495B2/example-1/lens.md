# Zoom lens, 15 elements, 10.3 to 14.2 mm, f/3.5 to 3.88

- lens: US9052495B2/example-1
- source: US9052495B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 10.3 to 14.2
- f_number: 3.5 to 3.88
- half_field_deg: 52.98 to 43.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and optical apparatus including the
same". It has 15 elements and 6 aspheric surfaces. The focal length is 10.3 to 14.2 mm at f/3.5 to
3.88, with a half field of 52.98 to 43.89 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d14 | d18 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 3.5 | 52.98 | 20.36 | 1 | 6.23 | 35 |
| 2 | 15.27 | 3.99 | 41.81 | 8.83 | 4.57 | 3.87 | 41.57 |
| 3 | 21.34 | 4.6 | 32.62 | 2 | 6.45 | 1.64 | 51.36 |
| 4 | 12.67 | 3.73 | 47.16 | 13.79 | 3 | 5.03 | 37.88 |
| 5 | 14.2 | 3.88 | 43.89 | 10.65 | 3.99 | 4.33 | 40 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -319.141 | 3.5 | 1.58313 / 59.4 | element 1, asphere |
| 2 | 18.857 | 1.93 | air |  |
| 3 | 140.907 | 2.38 | 1.6404 / 18.9 | element 2, asphere |
| 4 | 63.695 | 11.43 | air | asphere |
| 5 | -69.557 | 1.5 | 1.7725 / 49.6 | element 3 |
| 6 | 20.374 | 0.81 | air |  |
| 7 | 21.384 | 4.3 | 1.84666 / 23.8 | element 4 |
| 8 | 91.356 | d8 | air |  |
| 9 | 508.092 | 1.3 | 1.90366 / 31.3 | element 5 |
| 10 | 11.43 | 4.15 | 1.65412 / 39.7 | element 6 |
| 11 | -56.784 | 2.21 | air |  |
| 12 | infinity | 1.29 | air | stop |
| 13 | 27.028 | 2.94 | 1.51742 / 52.4 | element 7 |
| 14 | -23.13 | d14 | air |  |
| 15 | -27.846 | 0.8 | 1.7725 / 49.6 | element 8 |
| 16 | 31.888 | 0.15 | air |  |
| 17 | 23.752 | 2.2 | 1.84666 / 23.8 | element 9 |
| 18 | 119.997 | d18 | air |  |
| 19 | 25.216 | 3.66 | 1.48749 / 70.2 | element 10 |
| 20 | -25.23 | 1 | 1.90366 / 31.3 | element 11 |
| 21 | 31.73 | 0.79 | air |  |
| 22 | 48.864 | 2.39 | 1.6404 / 18.9 | element 12, asphere |
| 23 | -29.849 | 0.1 | air | asphere |
| 24 | 82.307 | 4.63 | 1.48749 / 70.2 | element 13 |
| 25 | -15.84 | 0.15 | air |  |
| 26 | -43.656 | 1 | 1.6355 / 23.9 | element 14 |
| 27 | 19.695 | 0.21 | air |  |
| 28 | 17.359 | 5.71 | 1.48749 / 70.2 | element 15 |
| 29 | -649.985 | d29 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.92019E-05 | -5.87235E-08 | 8.77111E-11 | -6.94517E-14 | 2.55497E-17 |
| 3 | 0 | 1.49178E-04 | -2.10295E-07 | -1.15204E-10 | 6.01634E-13 | -4.65199E-16 |
| 4 | 0 | 1.65356E-04 | 1.63395E-07 | -1.52309E-09 | -3.16468E-12 | 2.22892E-14 |
| 22 | 0 | 1.35298E-05 | -6.6106E-09 | -3.12384E-09 | -6.54127E-11 | 7.25207E-13 |
| 23 | 0 | 3.64403E-05 | 2.26761E-07 | -2.61424E-09 | -5.36396E-11 | 3.99885E-13 |
| 29 | 0 | 4.66521E-05 | -9.6997E-08 | 5.51644E-09 | -5.89444E-11 | 2.23821E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35 | mm | 0.14 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 15.27 | mm | 0.0611 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.57 | mm | 0.166 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 21.34 | mm | 0.0854 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 51.36 | mm | 0.205 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 12.67 | mm | 0.0507 | printed | TABLE-US-00001 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 37.88 | mm | 0.152 | printed | TABLE-US-00001 or the text next to it |
| f_5 | focal length | position 5 | 14.2 | mm | 0.0568 | printed | TABLE-US-00001 or the text next to it |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 40 | mm | 0.16 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
