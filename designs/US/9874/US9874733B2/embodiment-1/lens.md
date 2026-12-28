# Zoom lens, 7 elements, 18.61 to 53.35 mm, f/3.63 to 6.48

- lens: US9874733B2/embodiment-1
- source: US9874733B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.61 to 53.35
- f_number: 3.63 to 6.48
- half_field_deg: 36.28 to 14.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 7 elements and 6 aspheric surfaces. The focal length is 18.61 to 53.35
mm at f/3.63 to 6.48, with a half field of 36.28 to 14.36 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d15 |
|---|---|---|---|---|---|
| 1 | 18.61 | 3.63 | 36.28 | 33.31 | 35.24 |
| 2 | 36 | 5.05 | 20.78 | 10.45 | 52.12 |
| 3 | 53.35 | 6.48 | 14.36 | 2.5 | 68.96 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42 | 1.3 | 1.62299 / 58.2 | element 1 |
| 2 | 13.475 | 6.8 | air |  |
| 3 | 31.714 | 2 | 1.52996 / 55.8 | element 2, asphere |
| 4 | 15.099 | 4.23 | air | asphere |
| 5 | 15.704 | 2.7 | 1.607 / 27 | element 3, asphere |
| 6 | 24.593 | d6 | air | asphere |
| 7 | 14.322 | 3.42 | 1.52996 / 55.8 | element 4, asphere |
| 8 | -48.566 | 1 | air | asphere |
| 9 | infinity | 1 | air | stop |
| 10 | 35.544 | 2.15 | 1.62299 / 58.2 | element 5 |
| 11 | -51.641 | 0.15 | air |  |
| 12 | -828.623 | 1 | 1.90366 / 31.3 | element 6 |
| 13 | 13.977 | 4.03 | air |  |
| 14 | -25.058 | 1.28 | 1.62299 / 58.2 | element 7 |
| 15 | -15.04 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 5.2395E-06 | 6.32236E-07 | -5.7171E-09 | 2.51753E-11 | -4.89546E-14 |
| 4 | 0.320136 | -1.21364E-04 | 2.009E-06 | -2.69475E-08 | 1.63123E-10 | -4.99117E-13 |
| 5 | 0 | -1.56604E-04 | 2.36856E-06 | -3.1793E-08 | 2.19801E-10 | -6.01293E-13 |
| 6 | 0 | -1.10814E-04 | 1.91068E-06 | -2.6546E-08 | 1.92591E-10 | -5.25703E-13 |
| 7 | 0 | -2.76786E-05 | -5.41984E-07 | 8.50727E-09 | -1.98067E-11 | -1.61398E-12 |
| 8 | 0 | 6.95307E-05 | -1.01381E-06 | 3.09429E-08 | -4.95095E-10 | 2.02946E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.61 | mm | 0.0744 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35.24 | mm | 0.141 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.28 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 36 | mm | 0.144 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 52.12 | mm | 0.208 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.78 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 53.35 | mm | 0.213 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 68.96 | mm | 0.276 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.36 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 13.0446): the printed height is that without distortion.
