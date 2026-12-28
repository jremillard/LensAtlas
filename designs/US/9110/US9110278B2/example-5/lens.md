# Zoom lens, 16 elements, 11.3 to 23.3 mm, f/4.1

- lens: US9110278B2/example-5
- source: US9110278B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.3 to 23.3
- f_number: 4.1
- half_field_deg: 62.42 to 42.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including same". It has 16 elements and 4 aspheric surfaces. The focal length is 11.3 to 23.3 mm at
f/4.1, with a half field of 62.42 to 42.88 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d16 | d31 |
|---|---|---|---|---|---|---|
| 1 | 11.3 | 4.1 | 62.42 | 38.24 | 4.45 | 38.818094 |
| 2 | 18 | 4.1 | 50.24 | 12.09 | 4.92 | 52.458087 |
| 3 | 23.3 | 4.1 | 42.88 | 2 | 5.49 | 63.325145 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.312 | 3.5 | 1.7725 / 49.6 | element 1 |
| 2 | 38.244 | 4.47 | air | asphere |
| 3 | 38.87 | 3.5 | 1.58313 / 59.4 | element 2 |
| 4 | 15.593 | 16.34 | air | asphere |
| 5 | 99.417 | 2.8 | 1.854 / 40.4 | element 3 |
| 6 | 42.615 | 7.83 | air | asphere |
| 7 | -776.355 | 2 | 1.59522 / 67.7 | element 4 |
| 8 | 28.871 | 7.16 | air |  |
| 9 | -87.686 | 1.7 | 1.59522 / 67.7 | element 5 |
| 10 | 42.873 | 1.96 | air |  |
| 11 | 44.127 | 7.02 | 1.883 / 40.8 | element 6 |
| 12 | -95.316 | d12 | air |  |
| 13 | infinity | 0.5 | air | stop |
| 14 | 23.763 | 1 | 1.91082 / 35.3 | element 7 |
| 15 | 13.492 | 5.71 | 1.6398 / 34.5 | element 8 |
| 16 | 217.234 | d16 | air |  |
| 17 | 74.209 | 4.53 | 1.54814 / 45.8 | element 9 |
| 18 | -24.27 | 0.15 | air |  |
| 19 | -26.867 | 0.9 | 1.91082 / 35.3 | element 10 |
| 20 | 87.166 | 0.15 | air |  |
| 21 | 26.548 | 4.05 | 1.59551 / 39.2 | element 11 |
| 22 | -169.73 | 1.5 | air |  |
| 23 | infinity | 0 | air |  |
| 24 | 62.658 | 0.9 | 1.83481 / 42.7 | element 12 |
| 25 | 12.87 | 4.64 | 1.497 / 81.5 | element 13 |
| 26 | 53.585 | 0.15 | air |  |
| 27 | 21.447 | 6.3 | 1.497 / 81.5 | element 14 |
| 28 | -20.357 | 0.15 | air |  |
| 29 | -32.621 | 0.9 | 1.7725 / 49.6 | element 15 |
| 30 | 14.904 | 6.72 | 1.58313 / 59.4 | element 16 |
| 31 | -45.303 | d31 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.13417E-05 | -1.81623E-08 | 9.88199E-12 | 2.9456E-15 | -4.09193E-18 | 0 |
| 4 | -1.20063 | -1.8406E-05 | 6.29694E-08 | 2.25242E-12 | -1.81953E-13 | 1.4086E-16 | 0 |
| 6 | -0.875669 | 1.49897E-05 | -5.16486E-08 | 3.27081E-10 | -8.48991E-13 | 1.14217E-15 | -7.2533E-20 |
| 31 | 11.6406 | 2.90717E-05 | 8.11969E-08 | -2.52083E-10 | 3.27569E-12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.82 | mm | 0.155 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 62.42 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 52.47 | mm | 0.21 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 50.24 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 23.3 | mm | 0.0932 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 63.34 | mm | 0.253 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 42.88 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
