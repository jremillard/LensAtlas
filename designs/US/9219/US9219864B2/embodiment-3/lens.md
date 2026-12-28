# Zoom lens, 14 elements, 9.5 to 17.52 mm, f/4.64 to 5.55

- lens: US9219864B2/embodiment-3
- source: US9219864B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 9.5 to 17.52
- f_number: 4.64 to 5.55
- half_field_deg: 55.17 to 37.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 2 aspheric surfaces. The focal length is 9.5 to 17.52 mm
at f/4.64 to 5.55, with a half field of 55.17 to 37.95 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d12 | d21 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.5 | 4.64 | 55.17 | 29.73 | 1.84 | 1.36 | 4.71 | 38 |
| 2 | 14.52 | 5.21 | 43.26 | 10.89 | 1.46 | 2.28 | 4.19 | 47.58 |
| 3 | 19.7 | 5.8 | 34.74 | 1.43 | 1.1 | 3.65 | 3.19 | 56.42 |
| 4 | 11.59 | 4.88 | 49.68 | 19.99 | 1.67 | 1.6 | 4.64 | 42.24 |
| 5 | 17.52 | 5.55 | 37.95 | 4.71 | 1.25 | 3.08 | 3.61 | 52.74 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.396 | 1.7 | 1.72916 / 54.7 | element 1 |
| 2 | 31.391 | 0.5 | air |  |
| 3 | 31.434 | 3 | 1.52996 / 55.8 | element 2 |
| 4 | 19.441 | 20 | air | asphere |
| 5 | 75.91 | 1 | 1.883 / 40.8 | element 3 |
| 6 | 14.489 | 8.32 | air |  |
| 7 | -22.575 | 1 | 1.59522 / 67.7 | element 4 |
| 8 | 231.982 | 0.15 | air |  |
| 9 | 64.13 | 3.98 | 1.72047 / 34.7 | element 5 |
| 10 | -32.388 | d10 | air |  |
| 11 | -64.356 | 1.87 | 1.48749 / 70.2 | element 6 |
| 12 | -26.659 | d12 | air |  |
| 13 | 24.225 | 0.5 | 1.91082 / 35.3 | element 7 |
| 14 | 11.816 | 3.31 | 1.60342 / 38 | element 8 |
| 15 | -165.873 | 1.94 | air |  |
| 16 | infinity | 6.87 | air | stop |
| 17 | -12.779 | 0.5 | 1.883 / 40.8 | element 9 |
| 18 | 14.863 | 3.88 | 1.64769 / 33.8 | element 10 |
| 19 | -14.534 | 0.1 | air |  |
| 20 | 23.873 | 3.94 | 1.43875 / 94.9 | element 11 |
| 21 | -14.243 | d21 | air |  |
| 22 | -184.591 | 0.7 | 1.91082 / 35.3 | element 12 |
| 23 | 56.934 | d23 | air |  |
| 24 | 54.627 | 0.7 | 1.91082 / 35.3 | element 13 |
| 25 | 15.84 | 4.36 | 1.55332 / 71.7 | element 14 |
| 26 | -33.715 | d26 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -0.475949 | -8.83418E-06 | -2.62348E-09 | -6.11182E-11 | 1.11613E-13 | -1.08535E-16 |
| 26 | 0 | 8.6932E-06 | -5.05138E-08 | 2.89866E-09 | -5.15025E-11 | 3.9515E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38 | mm | 0.152 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 55.17 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 14.52 | mm | 0.0581 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.58 | mm | 0.19 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 43.26 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 19.7 | mm | 0.0788 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 56.42 | mm | 0.226 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 34.74 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 11.59 | mm | 0.0464 | printed | TABLE-US-00003 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 42.24 | mm | 0.169 | printed | TABLE-US-00003 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 49.68 deg, position 4 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |
| f_5 | focal length | position 5 | 17.52 | mm | 0.0701 | printed | TABLE-US-00003 or the text next to it |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 52.74 | mm | 0.211 | printed | TABLE-US-00003 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 37.95 deg, position 5 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants, aspheric terms.
- **Doubtful value** `ih_1` (calculated 13.1547): the printed height is that without distortion.
