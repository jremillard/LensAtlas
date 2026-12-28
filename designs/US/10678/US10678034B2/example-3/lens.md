# Zoom lens, 18 elements, 16.4 to 34 mm, f/2.88 to 2.87

- lens: US10678034B2/example-3
- source: US10678034B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.4 to 34
- f_number: 2.88 to 2.87
- half_field_deg: 54 to 29.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and method for manufacturing variable magnification optical system". It has 18 elements
and 5 aspheric surfaces. The focal length is 16.4 to 34 mm at f/2.88 to 2.87, with a half field of
54 to 29.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d16 | d21 | d24 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.4 | 2.88 | 54 | 25.6 | 3 | 2 | 12 | 25.339 |
| 2 | 23.5 | 2.85 | 39.8 | 11.916 | 9.806 | 5.039 | 6.434 | 31.627 |
| 3 | 34 | 2.87 | 29.5 | 2 | 18.528 | 2 | 1.2 | 44.226 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 168.38636 | 3 | 1.7669 / 46.9 | element 1, asphere |
| 2 | 16.7164 | 12.168 | air | asphere |
| 3 | -132.14592 | 1.7 | 1.7669 / 46.9 | element 2, asphere |
| 4 | 134.95206 | 1.9 | air |  |
| 5 | -243.29246 | 1.7 | 1.497 / 81.7 | element 3 |
| 6 | 51.76998 | 1.2 | air |  |
| 7 | 49.16596 | 5.282 | 1.7552 / 27.6 | element 4 |
| 8 | -184.55701 | d8 | air |  |
| 9 | 42.289 | 4.491 | 1.64769 / 33.7 | element 5 |
| 10 | -283.89703 | 0.1 | air |  |
| 11 | 49.70559 | 0.999 | 1.84666 / 23.8 | element 6 |
| 12 | 19.12296 | 4.835 | 1.60342 / 38 | element 7 |
| 13 | 52.76752 | 6.085 | air |  |
| 14 | 53.11057 | 6.255 | 1.497 / 81.7 | element 8 |
| 15 | -33.51166 | 1.4 | 1.84666 / 23.8 | element 9 |
| 16 | -47.05744 | d16 | air |  |
| 17 | infinity | 3.263 | air | stop |
| 18 | -39.36811 | 1.3 | 1.90366 / 31.3 | element 10 |
| 19 | 217.23501 | 0.099 | air |  |
| 20 | 80.07138 | 3.361 | 1.84666 / 23.8 | element 11 |
| 21 | -72.96748 | d21 | air |  |
| 22 | -75.94681 | 1.3 | 1.804 / 46.6 | element 12 |
| 23 | 32.26272 | 3.644 | 1.80518 / 25.4 | element 13 |
| 24 | 182.89657 | d24 | air | asphere |
| 25 | 31.94239 | 7.389 | 1.497 / 81.7 | element 14 |
| 26 | -48.60077 | 0.1 | air |  |
| 27 | 41.92922 | 8.209 | 1.497 / 81.7 | element 15 |
| 28 | -28 | 1.5 | 1.7495 / 35.2 | element 16 |
| 29 | 117.62625 | 0.518 | air |  |
| 30 | 67.34233 | 7.882 | 1.497 / 81.7 | element 17 |
| 31 | -60 | 2 | 1.8061 / 41 | element 18 |
| 32 | 468.65935 | d32 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.93012E-06 | -2.42361E-09 | -3.50001E-12 | 6.82597E-15 |
| 2 | -1 | 9.23814E-06 | -3.45504E-09 | 9.54947E-11 | -3.15535E-13 |
| 3 | 0 | -2.60282E-06 | -3.46987E-09 | 5.33701E-11 | -2.20299E-13 |
| 24 | 0 | -1.37016E-06 | -1.51547E-09 | 2.18954E-11 | -6.25589E-14 |
| 32 | 0 | 1.88211E-05 | 1.24803E-08 | 1.76466E-11 | 3.26274E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.4 | mm | 0.0656 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 25.339 | mm | 0.101 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 54.0 deg, position 1 | 20 | mm | 0.4 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 23.5 | mm | 0.094 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.627 | mm | 0.127 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 39.8 deg, position 2 | 20 | mm | 0.4 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 34 | mm | 0.136 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 44.226 | mm | 0.177 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 29.5 deg, position 3 | 20 | mm | 0.4 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
