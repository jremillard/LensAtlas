# Zoom lens, 18 elements, 16.4 to 34 mm, f/2.85

- lens: US10678034B2/example-1
- source: US10678034B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.4 to 34
- f_number: 2.85
- half_field_deg: 53.9 to 30.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and method for manufacturing variable magnification optical system". It has 18 elements
and 5 aspheric surfaces. The focal length is 16.4 to 34 mm at f/2.85, with a half field of 53.9 to
30.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d24 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.4 | 2.85 | 53.9 | 25.6 | 5.565 | 3 | 12 | 27.426 |
| 2 | 23.5 | 2.84 | 40.6 | 10 | 12.41 | 9.997 | 5.006 | 36.177 |
| 3 | 34 | 2.85 | 30.1 | 2 | 5.867 | 14.864 | 1.2 | 49.659 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.72719 | 3 | 1.7669 / 46.9 | element 1, asphere |
| 2 | 16.78385 | 12.144 | air | asphere |
| 3 | -146.50988 | 1.7 | 1.7669 / 46.9 | element 2, asphere |
| 4 | 112.0799 | 2.219 | air |  |
| 5 | -201.75172 | 1.7 | 1.497 / 81.7 | element 3 |
| 6 | 50.54104 | 1.2 | air |  |
| 7 | 47.54818 | 5.221 | 1.7552 / 27.6 | element 4 |
| 8 | -219.28043 | d8 | air |  |
| 9 | 46.75733 | 3.989 | 1.64769 / 33.7 | element 5 |
| 10 | -272.45513 | 0.1 | air |  |
| 11 | 50.36118 | 1 | 1.84666 / 23.8 | element 6 |
| 12 | 19.87141 | 4.835 | 1.60342 / 38 | element 7 |
| 13 | 62.52826 | d13 | air |  |
| 14 | 48.51662 | 6.297 | 1.497 / 81.7 | element 8 |
| 15 | -35.93964 | 1.4 | 1.84666 / 23.8 | element 9 |
| 16 | -54.11218 | d16 | air |  |
| 17 | infinity | 3.263 | air | stop |
| 18 | -42.29429 | 1.3 | 1.90366 / 31.3 | element 10 |
| 19 | 142.58723 | 0.1 | air |  |
| 20 | 81.26353 | 3.89 | 1.84666 / 23.8 | element 11 |
| 21 | -56.98684 | 2 | air |  |
| 22 | -67.55578 | 1.3 | 1.804 / 46.6 | element 12 |
| 23 | 33.77804 | 3.516 | 1.80518 / 25.4 | element 13 |
| 24 | 150.14014 | d24 | air | asphere |
| 25 | 32.07862 | 7.401 | 1.497 / 81.7 | element 14 |
| 26 | -48.27408 | 0.1 | air |  |
| 27 | 44.80816 | 8.054 | 1.497 / 81.7 | element 15 |
| 28 | -28 | 1.5 | 1.7495 / 35.2 | element 16 |
| 29 | 112.01929 | 0.5 | air |  |
| 30 | 60.44099 | 6.3 | 1.497 / 81.7 | element 17 |
| 31 | -60 | 2 | 1.8061 / 41 | element 18 |
| 32 | 983.65534 | d32 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.21315E-06 | -2.13704E-09 | -5.22294E-12 | 7.8963E-15 |
| 2 | -1 | 9.8661E-06 | -4.32155E-09 | 1.14702E-10 | -3.66795E-13 |
| 3 | 0 | -2.67699E-06 | 1.28816E-10 | 4.17268E-11 | -1.97814E-13 |
| 24 | 0 | -1.85215E-06 | 1.82819E-10 | 7.49821E-12 | -1.11725E-14 |
| 32 | 0 | 1.6769E-05 | 8.61235E-09 | 1.61417E-11 | 9.86306E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.4 | mm | 0.0656 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 27.426 | mm | 0.11 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 53.9 deg, position 1 | 20 | mm | 0.4 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 23.5 | mm | 0.094 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 36.177 | mm | 0.145 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 40.6 deg, position 2 | 20 | mm | 0.4 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 34 | mm | 0.136 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 49.659 | mm | 0.199 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 30.1 deg, position 3 | 20 | mm | 0.4 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
