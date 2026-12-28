# Zoom lens, 18 elements, 16.4 to 34 mm, f/2.88 to 2.93

- lens: US10678034B2/example-6
- source: US10678034B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.4 to 34
- f_number: 2.88 to 2.93
- half_field_deg: 54 to 29.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and method for manufacturing variable magnification optical system". It has 18 elements
and 5 aspheric surfaces. The focal length is 16.4 to 34 mm at f/2.88 to 2.93, with a half field of
54 to 29.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d21 | d24 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.4 | 2.88 | 54 | 25.987 | 7.006 | 3 | 2 | 14.086 | 26.43 |
| 2 | 23.5 | 2.88 | 40.5 | 9.457 | 12.655 | 9.141 | 3.664 | 5.661 | 35.126 |
| 3 | 34 | 2.93 | 29.6 | 2.038 | 5.93 | 20.142 | 2 | 1.2 | 45.401 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 151.57543 | 3 | 1.7669 / 46.9 | element 1, asphere |
| 2 | 16.7164 | 11.694 | air | asphere |
| 3 | -185.40568 | 1.7 | 1.7669 / 46.9 | element 2, asphere |
| 4 | 99.91509 | 2.17 | air |  |
| 5 | -274.1923 | 1.7 | 1.497 / 81.7 | element 3 |
| 6 | 49.1009 | 1.36 | air |  |
| 7 | 48.81906 | 5.099 | 1.7552 / 27.6 | element 4 |
| 8 | -219.36815 | d8 | air |  |
| 9 | 46.26831 | 4.082 | 1.64769 / 33.7 | element 5 |
| 10 | -187.68256 | 0.1 | air |  |
| 11 | 56.37531 | 1 | 1.84666 / 23.8 | element 6 |
| 12 | 19.88291 | 4.835 | 1.60342 / 38 | element 7 |
| 13 | 62.23978 | d13 | air |  |
| 14 | 50.91403 | 6.157 | 1.497 / 81.7 | element 8 |
| 15 | -37.11951 | 1.4 | 1.84666 / 23.8 | element 9 |
| 16 | -49.12403 | d16 | air |  |
| 17 | infinity | 3.263 | air | stop |
| 18 | -37.34848 | 1.3 | 1.90366 / 31.3 | element 10 |
| 19 | 339.67895 | 1.232 | air |  |
| 20 | 109.52156 | 3.549 | 1.84666 / 23.8 | element 11 |
| 21 | -57.24803 | d21 | air |  |
| 22 | -96.39093 | 1.3 | 1.804 / 46.6 | element 12 |
| 23 | 33.7048 | 3.529 | 1.80518 / 25.4 | element 13 |
| 24 | 130.78415 | d24 | air | asphere |
| 25 | 30.94169 | 7.448 | 1.497 / 81.7 | element 14 |
| 26 | -51.16421 | 0.1 | air |  |
| 27 | 51.2638 | 7.685 | 1.497 / 81.7 | element 15 |
| 28 | -28.22102 | 1.5 | 1.7495 / 35.2 | element 16 |
| 29 | 70.36935 | 1.879 | air |  |
| 30 | 44.3624 | 6.229 | 1.497 / 81.7 | element 17 |
| 31 | -60 | 2 | 1.8061 / 41 | element 18 |
| 32 | 8552.2541 | d32 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.52765E-06 | -2.32063E-09 | -3.31568E-12 | 6.28041E-15 |
| 2 | -1 | 8.5881E-06 | -3.90468E-10 | 8.78796E-11 | -3.06104E-13 |
| 3 | 0 | -2.38304E-06 | 2.33737E-10 | 4.37038E-11 | -1.95636E-13 |
| 24 | 0 | -1.34495E-06 | -1.30741E-09 | 1.88294E-11 | -4.98252E-14 |
| 32 | 0 | 1.59358E-05 | 1.01734E-08 | 8.62033E-12 | 3.21603E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.4 | mm | 0.0656 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 26.43 | mm | 0.106 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 54.0 deg, position 1 | 20 | mm | 0.4 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 23.5 | mm | 0.094 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 35.126 | mm | 0.141 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 40.5 deg, position 2 | 20 | mm | 0.4 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 34 | mm | 0.136 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 45.401 | mm | 0.182 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 29.6 deg, position 3 | 20 | mm | 0.4 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
