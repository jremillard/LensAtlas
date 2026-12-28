# Zoom lens, 7 elements, 18.61 to 53.35 mm, f/3.63 to 6.48

- lens: US9874733B2/embodiment-2
- source: US9874733B2
- example: Embodiment 2, TABLE-US-00002 in text.md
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

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 18.61 | 3.63 | 36.28 | 33.76 | 4.09 | 35.2 |
| 2 | 36 | 5.04 | 20.78 | 10.56 | 4.05 | 52.22 |
| 3 | 53.35 | 6.48 | 14.36 | 2.5 | 3.89 | 69.18 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42 | 1.3 | 1.62299 / 58.2 | element 1 |
| 2 | 13.543 | 7.4 | air |  |
| 3 | 43.153 | 2 | 1.52996 / 55.8 | element 2, asphere |
| 4 | 17.497 | 4.4 | air | asphere |
| 5 | 16.618 | 2.71 | 1.607 / 27 | element 3, asphere |
| 6 | 26.497 | d6 | air | asphere |
| 7 | 14.279 | 3.7 | 1.52996 / 55.8 | element 4, asphere |
| 8 | -42.584 | 1 | air | asphere |
| 9 | infinity | 1 | air | stop |
| 10 | 31.287 | 2.03 | 1.62299 / 58.2 | element 5 |
| 11 | -68.393 | 0.15 | air |  |
| 12 | -837.18 | 1 | 1.90366 / 31.3 | element 6 |
| 13 | 13.649 | d13 | air |  |
| 14 | -22.83 | 1.24 | 1.62299 / 58.2 | element 7 |
| 15 | -14.61 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 3.53242E-06 | 7.70068E-07 | -7.52597E-09 | 3.6506E-11 | -7.3392E-14 |
| 4 | 0.751956 | -1.23018E-04 | 2.24191E-06 | -2.91487E-08 | 1.73129E-10 | -4.92234E-13 |
| 5 | 0 | -1.52118E-04 | 2.48449E-06 | -3.12095E-08 | 2.01923E-10 | -5.36324E-13 |
| 6 | 0 | -1.04903E-04 | 1.97658E-06 | -2.58047E-08 | 1.7465E-10 | -4.69457E-13 |
| 7 | 0 | -3.24284E-05 | -5.17394E-07 | 1.09583E-08 | -1.18572E-10 | -4.60043E-13 |
| 8 | 0 | 6.16518E-05 | -8.87476E-07 | 2.7825E-08 | -4.68957E-10 | 2.19213E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.61 | mm | 0.0744 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35.2 | mm | 0.141 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.28 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 36 | mm | 0.144 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 52.22 | mm | 0.209 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.78 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 53.35 | mm | 0.213 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 69.18 | mm | 0.277 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.36 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 13.022): the printed height is that without distortion.
