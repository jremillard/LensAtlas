# Zoom lens, 18 elements, 16.4 to 34 mm, f/2.86 to 2.81

- lens: US10606047B2/example-2
- source: US10606047B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.4 to 34
- f_number: 2.86 to 2.81
- half_field_deg: 53.8 to 29.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and method for manufacturing variable magnification optical system". It has 18 elements
and 5 aspheric surfaces. The focal length is 16.4 to 34 mm at f/2.86 to 2.81, with a half field of
53.8 to 29.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d16 | d24 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 16.4 | 2.86 | 53.8 | 28.281 | 3 | 14.025 | 25.145 |
| 2 | 23.5 | 2.79 | 40.1 | 12.865 | 12.629 | 7.93 | 31.652 |
| 3 | 34 | 2.81 | 29.9 | 2 | 18.705 | 1.2 | 45.295 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150.10753 | 3 | 1.7669 / 46.9 | element 1, asphere |
| 2 | 16.7164 | 11.635 | air | asphere |
| 3 | -200 | 1.7 | 1.7669 / 46.9 | element 2, asphere |
| 4 | 110.26615 | 3.043 | air |  |
| 5 | -91.18897 | 1.7 | 1.497 / 81.7 | element 3 |
| 6 | 92.62695 | 1.2 | air |  |
| 7 | 59.51795 | 4.893 | 1.7552 / 27.6 | element 4 |
| 8 | -144.55653 | d8 | air |  |
| 9 | 54.17771 | 3.853 | 1.57957 / 53.7 | element 5 |
| 10 | -168.15683 | 0.1 | air |  |
| 11 | 48.15476 | 1.4 | 1.84666 / 23.8 | element 6 |
| 12 | 20.82567 | 4.835 | 1.60342 / 38 | element 7 |
| 13 | 71.9801 | 5.918 | air |  |
| 14 | 58.01895 | 5.14 | 1.5168 / 63.9 | element 8 |
| 15 | -52.48261 | 1.4 | 1.84666 / 23.8 | element 9 |
| 16 | -74.41904 | d16 | air |  |
| 17 | infinity | 3.263 | air | stop |
| 18 | -43.11863 | 1.3 | 1.90265 / 35.7 | element 10 |
| 19 | -3362.0037 | 0.1 | air |  |
| 20 | 104.17981 | 3.392 | 1.84666 / 23.8 | element 11 |
| 21 | -70.96939 | 2 | air |  |
| 22 | -123.26792 | 1.3 | 1.804 / 46.6 | element 12 |
| 23 | 39.25731 | 2.9 | 1.80518 / 25.4 | element 13 |
| 24 | 97.15002 | d24 | air | asphere |
| 25 | 33.1469 | 7.392 | 1.497 / 81.7 | element 14 |
| 26 | -45.99196 | 0.1 | air |  |
| 27 | 42.33821 | 8.071 | 1.497 / 81.7 | element 15 |
| 28 | -28 | 1.5 | 1.801 / 34.9 | element 16 |
| 29 | 51.31589 | 0.526 | air |  |
| 30 | 39.34858 | 5.507 | 1.497 / 81.7 | element 17 |
| 31 | -147.88723 | 2 | 1.8061 / 41 | element 18 |
| 32 | 527.01174 | d32 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.26673E-06 | -8.06378E-10 | -5.17432E-12 | 6.92202E-15 |
| 2 | -1 | 7.3997E-06 | -1.69408E-09 | 8.62137E-11 | -2.7605E-13 |
| 3 | 0 | -3.24223E-06 | -1.8295E-09 | 4.19496E-11 | -1.68279E-13 |
| 24 | 0 | -1.72282E-06 | -2.38905E-09 | 2.61824E-11 | -6.18766E-14 |
| 32 | 0 | 1.58498E-05 | 1.18507E-08 | -1.55976E-11 | 3.21472E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.4 | mm | 0.0656 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 25.145 | mm | 0.101 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 53.8 deg, position 1 | 20 | mm | 0.4 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 23.5 | mm | 0.094 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.652 | mm | 0.127 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 34 | mm | 0.136 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 45.295 | mm | 0.181 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
