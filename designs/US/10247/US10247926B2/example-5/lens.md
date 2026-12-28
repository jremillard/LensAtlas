# Zoom lens, 16 elements, 11.33 to 23.28 mm, f/4.12

- lens: US10247926B2/example-5
- source: US10247926B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.33 to 23.28
- f_number: 4.12
- half_field_deg: 62.36 to 42.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including the same". It has 16 elements and 4 aspheric surfaces. The focal length is 11.33 to 23.28
mm at f/4.12, with a half field of 62.36 to 42.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d12 | d13 | d14 | d20 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 11.33 | 4.12 | 62.36 | 26.65 | 9.51 | 1.68 | 3.6 | 39.87 |
| 2 | 17.31 | 4.12 | 51.33 | 7.99 | 6.65 | 1.5 | 3.77 | 52.66 |
| 3 | 23.28 | 4.12 | 42.9 | 0.46 | 3.79 | 1.33 | 3.95 | 65.44 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.603 | 3.1 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 33.217 | 10.79 | air |  |
| 3 | 42.81 | 3.2 | 1.58443 / 59.38 | element 2 |
| 4 | 19.626 | 11.01 | air | asphere |
| 5 | 97.682 | 2.6 | 1.85 / 40.3 | element 3 |
| 6 | 47.194 | 4.86 | air | asphere |
| 7 | 104.629 | 1.3 | 1.59522 / 67.74 | element 4 |
| 8 | 23.066 | 8.57 | air |  |
| 9 | -59.509 | 1.15 | 1.43875 / 94.93 | element 5 |
| 10 | 61.223 | 1.37 | air |  |
| 11 | 40.311 | 6.4 | 1.67542 / 34.82 | element 6 |
| 12 | -108.552 | d12 | air |  |
| 13 | infinity | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 21.129 | 1.1 | 2.001 / 29.13 | element 7 |
| 16 | 15.857 | 7.38 | 1.57501 / 41.5 | element 8 |
| 17 | -34.246 | 2.04 | air |  |
| 18 | -26.178 | 0.9 | 1.91082 / 35.25 | element 9 |
| 19 | 66.959 | 2.28 | 1.80518 / 25.42 | element 10 |
| 20 | -88.6 | d20 | air |  |
| 21 | 29.229 | 0.95 | 1.883 / 40.76 | element 11 |
| 22 | 14.163 | 6.33 | 1.51742 / 52.43 | element 12 |
| 23 | -97.098 | 0.95 | 1.83481 / 42.71 | element 13 |
| 24 | 118.211 | 0.15 | air |  |
| 25 | 22.677 | 6.42 | 1.497 / 81.54 | element 14 |
| 26 | -27.39 | 0.2 | air |  |
| 27 | -192.943 | 1.1 | 1.883 / 40.76 | element 15 |
| 28 | 16.497 | 7 | 1.58313 / 59.38 | element 16 |
| 29 | -89.286 | d29 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 3.97453E-06 | -2.37157E-09 | 9.73394E-13 | 5.48083E-16 | -5.93036E-19 |
| 4 | -2.84288 | 3.47741E-05 | -5.87416E-08 | 1.5994E-11 | 1.01888E-14 | 0 |
| 6 | 0 | 1.107E-05 | 1.28647E-09 | 1.56313E-10 | -5.47642E-13 | 8.66625E-16 |
| 29 | 0 | 1.99813E-05 | 3.27109E-08 | 2.4E-11 | -1.17564E-13 | 6.20995E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.33 | mm | 0.0453 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.87 | mm | 0.159 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 62.36 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 17.31 | mm | 0.0692 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 52.66 | mm | 0.211 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 51.33 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 23.28 | mm | 0.0931 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.44 | mm | 0.262 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 42.9 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 16.0925): the printed height is that without distortion.
