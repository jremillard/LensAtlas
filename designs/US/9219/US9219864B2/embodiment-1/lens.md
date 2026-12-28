# Zoom lens, 14 elements, 10.3 to 17.46 mm, f/4.64 to 5.71

- lens: US9219864B2/embodiment-1
- source: US9219864B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 17.46
- f_number: 4.64 to 5.71
- half_field_deg: 52.98 to 38.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 2 aspheric surfaces. The focal length is 10.3 to 17.46
mm at f/4.64 to 5.71, with a half field of 52.98 to 38.04 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d10 | d21 | d23 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 4.64 | 52.98 | 18.12 | 1.25 | 3.8 | 35.35 |
| 2 | 13.96 | 5.19 | 44.37 | 7.58 | 1.57 | 3.48 | 42.66 |
| 3 | 17.46 | 5.71 | 38.04 | 1.64 | 1.9 | 3.15 | 49.42 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.999 | 1.2 | 1.7725 / 49.6 | element 1 |
| 2 | 18.939 | 0.21 | air |  |
| 3 | 18.794 | 3 | 1.52996 / 55.8 | element 2 |
| 4 | 12.302 | 13.97 | air | asphere |
| 5 | 27.078 | 0.85 | 1.7725 / 49.6 | element 3 |
| 6 | 11.734 | 5.86 | air |  |
| 7 | -18.556 | 0.86 | 1.59522 / 67.7 | element 4 |
| 8 | -193.388 | 0.15 | air |  |
| 9 | 43.637 | 3.35 | 1.72047 / 34.7 | element 5 |
| 10 | -36.162 | d10 | air |  |
| 11 | -51.134 | 1.22 | 1.48749 / 70.2 | element 6 |
| 12 | -31.161 | 1.29 | air |  |
| 13 | 24.67 | 0.8 | 1.91082 / 35.3 | element 7 |
| 14 | 10.275 | 2.98 | 1.60342 / 38 | element 8 |
| 15 | -52.144 | 2.17 | air |  |
| 16 | infinity | 4.04 | air | stop |
| 17 | -69.148 | 0.8 | 1.83481 / 42.7 | element 9 |
| 18 | 10.223 | 3.33 | 1.64769 / 33.8 | element 10 |
| 19 | -84.53 | 0.15 | air |  |
| 20 | 16.445 | 4.22 | 1.497 / 81.5 | element 11 |
| 21 | -16.445 | d21 | air |  |
| 22 | -43.861 | 0.7 | 1.91082 / 35.3 | element 12 |
| 23 | 54.842 | d23 | air |  |
| 24 | 83.184 | 0.8 | 1.91082 / 35.3 | element 13 |
| 25 | 12.879 | 7.14 | 1.58313 / 59.4 | element 14 |
| 26 | -19.588 | d26 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -0.475949 | -3.84236E-05 | -7.6339E-08 | -6.26237E-10 | 3.48984E-12 | -1.12759E-14 |
| 26 | 0 | 1.25041E-05 | -1.14292E-07 | 4.98491E-09 | -1.03089E-10 | 7.40509E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35.35 | mm | 0.141 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 52.98 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 13.96 | mm | 0.0558 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 42.66 | mm | 0.171 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 44.37 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 17.46 | mm | 0.0698 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 49.42 | mm | 0.198 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 38.04 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
- **Doubtful value** `ih_1` (calculated 13.2187): the printed height is that without distortion.
