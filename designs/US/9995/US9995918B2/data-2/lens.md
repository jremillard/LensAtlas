# Zoom lens, 14 elements, 56.8 to 241.2 mm, f/4.16 to 5.88

- lens: US9995918B2/data-2
- source: US9995918B2
- example: Numerical Data 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.8 to 241.2
- f_number: 4.16 to 5.88
- half_field_deg: 13.52 to 3.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 5 aspheric surfaces. The focal length is 56.8 to 241.2
mm at f/4.16 to 5.88, with a half field of 13.52 to 3.24 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d15 | d21 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 56.8 | 4.16 | 13.52 | 5.41 | 31.63 | 19.88 | 4.1 | 9.3 | 39.68 |
| 2 | 133 | 5.18 | 5.86 | 40.62 | 14.21 | 13.27 | 3.27 | 10.13 | 63.72 |
| 3 | 241.2 | 5.88 | 3.24 | 60.36 | 1.5 | 12.89 | 2.03 | 11.37 | 76.81 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.111 | 7.55 | 1.48749 / 70.2 | element 1 |
| 2 | -217.75 | 0.2 | air |  |
| 3 | 107.076 | 2.5 | 1.58306 / 30.2 | element 2, asphere |
| 4 | 51.047 | d4 | air | asphere |
| 5 | 393.995 | 1 | 1.7495 / 35.3 | element 3 |
| 6 | 18.914 | 2.6 | 1.92286 / 18.9 | element 4 |
| 7 | 32.919 | 3.06 | air |  |
| 8 | -30.459 | 0.8 | 1.58913 / 61.1 | element 5 |
| 9 | -130.959 | d9 | air |  |
| 10 | -1915.736 | 2.54 | 1.804 / 46.6 | element 6 |
| 11 | -51.903 | 0.2 | air |  |
| 12 | 28.596 | 4.8 | 1.497 / 81.5 | element 7 |
| 13 | -63.009 | 1 | 1.91082 / 35.3 | element 8 |
| 14 | 128.891 | 4.14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | -125.242 | 1.29 | 1.8229 / 25.7 | element 9 |
| 17 | 42.902 | 0.24 | air |  |
| 18 | 56.91 | 3.11 | 1.72342 / 38 | element 10 |
| 19 | -53.334 | 0.68 | air |  |
| 20 | 25.213 | 2.98 | 1.58313 / 59.4 | element 11, asphere |
| 21 | 307.091 | d21 | air |  |
| 22 | -204.121 | 1.49 | 1.84666 / 23.8 | element 12 |
| 23 | -55.303 | 2 | air |  |
| 24 | -71.071 | 0.7 | 1.804 / 46.6 | element 13 |
| 25 | 25.122 | d25 | air |  |
| 26 | 44.821 | 2.09 | 1.58306 / 30.2 | element 14, asphere |
| 27 | 143.03 | d27 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -3.28852E-09 | -7.18541E-10 | -1.0393E-12 | -2.52055E-16 | 1.95339E-18 |
| 4 | 0 | 1.17029E-06 | 1.30889E-10 | -1.52389E-12 | -1.90898E-15 | 5.52736E-18 |
| 20 | 0 | -3.09458E-06 | -2.96795E-10 | -1.17099E-10 | 2.33552E-13 | 1.96595E-15 |
| 26 | 0 | 1.72262E-07 | -5.38878E-09 | 1.59563E-09 | -1.50506E-11 | 2.97817E-14 |
| 27 | 0 | 2.0819E-07 | 7.77213E-09 | 6.48847E-10 | 1.17877E-12 | -5.99422E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.8 | mm | 0.227 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.68 | mm | 0.159 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.52 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 133 | mm | 0.532 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 63.72 | mm | 0.255 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.86 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 241.2 | mm | 0.965 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 76.81 | mm | 0.307 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.24 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 13.3353): the printed height is that without distortion.
