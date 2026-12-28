# Zoom lens, 13 elements, 4.51 to 135 mm, f/1.8 to 4.9

- lens: US9146388B2/example-4
- source: US9146388B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.51 to 135
- f_number: 1.8 to 4.9
- half_field_deg: 32.04 to 1.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup device including
the same". It has 13 elements and 3 aspheric surfaces. The focal length is 4.51 to 135 mm at f/1.8
to 4.9, with a half field of 32.04 to 1.27 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 4.51 | 1.8 | 32.04 | 0.6 | 38.1 | 0.98 | 7.02 |
| 2 | 49.24 | 3.6 | 3.49 | 32.58 | 7.54 | 6.02 | 1.98 |
| 3 | 135 | 4.9 | 1.27 | 39.1 | 2.56 | 0.99 | 7.01 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.511 | 1.3 | 2.00069 / 25.5 | element 1 |
| 2 | 33.865 | 5.23 | 1.497 / 81.5 | element 2 |
| 3 | -252.957 | 0.15 | air |  |
| 4 | 33.735 | 2.66 | 1.59522 / 67.7 | element 3 |
| 5 | 85.661 | d5 | air |  |
| 6 | 55.88 | 0.55 | 1.883 / 40.8 | element 4 |
| 7 | 8.796 | 3.69 | air |  |
| 8 | -15.933 | 0.5 | 1.83481 / 42.7 | element 5 |
| 9 | 12.697 | 0.4 | air |  |
| 10 | 14.128 | 1.58 | 1.95906 / 17.5 | element 6 |
| 11 | infinity | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 10.033 | 3.89 | 1.76802 / 49.2 | element 7, asphere |
| 14 | 209.601 | 0.15 | air | asphere |
| 15 | 14.493 | 0.6 | 1.95906 / 17.5 | element 8 |
| 16 | 8.463 | 1.28 | air |  |
| 17 | 11.79 | 3.15 | 1.55332 / 71.7 | element 9 |
| 18 | -20.121 | d18 | air | asphere |
| 19 | 70.404 | 0.55 | 1.883 / 40.8 | element 10 |
| 20 | 5.868 | 1.07 | 1.92286 / 18.9 | element 11 |
| 21 | 8.13 | d21 | air |  |
| 22 | infinity | 9 | 1.90366 / 31.3 |  |
| 23 | infinity | 1.49 | air |  |
| 24 | 11.665 | 0.5 | 1.92286 / 18.9 | element 12 |
| 25 | 7.375 | 2.74 | 1.6968 / 55.5 | element 13 |
| 26 | -26.741 | 3.07 | air |  |
| 27 | infinity | 1.44 | 1.51633 / 64.1 |  |
| 28 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -0.0840076 | -1.18328E-05 | 7.48392E-09 | 2.64192E-09 |
| 14 | 0 | 1.75182E-04 | -6.2647E-07 | 0 |
| 18 | -13.0896 | -1.22274E-04 | 4.16829E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.51 | mm | 0.018 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.52 | mm | 0.0181 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.04 deg, position 1 | 2.82 | mm | 0.0564 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 49.24 | mm | 0.197 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.52 | mm | 0.0246 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 3.49 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 135 | mm | 0.54 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.52 | mm | 0.0675 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.27 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 2.59566): the printed height is that without distortion.
