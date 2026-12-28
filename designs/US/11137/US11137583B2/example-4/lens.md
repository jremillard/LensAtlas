# Zoom lens, 9 elements, 24.7 to 68 mm, f/3.65 to 5.8

- lens: US11137583B2/example-4
- source: US11137583B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 68
- f_number: 3.65 to 5.8
- half_field_deg: 37.42 to 17.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image capturing apparatus". It
has 9 elements and 5 aspheric surfaces. The focal length is 24.7 to 68 mm at f/3.65 to 5.8, with a
half field of 37.42 to 17.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 24.7 | 3.65 | 37.42 | 54.99 | 1.04 | 9.8 | 27.45 |
| 2 | 42.24 | 5.6 | 26.43 | 19.93 | 3.67 | 14.67 | 31.48 |
| 3 | 68 | 5.8 | 17.65 | 1.68 | 5.37 | 17.11 | 47.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.989 | 1.76 | 1.51633 / 64.1 | element 1 |
| 2 | 21.052 | 16.19 | air |  |
| 3 | -183.246 | 2 | 1.52996 / 55.8 | element 2, asphere |
| 4 | 82.014 | 0.15 | air | asphere |
| 5 | 63.524 | 3.15 | 1.92119 / 24 | element 3 |
| 6 | 132.98 | d6 | air |  |
| 7 | infinity | 2.81 | air | stop |
| 8 | 19.087 | 2.44 | 1.618 / 63.4 | element 4 |
| 9 | 44.966 | 6.09 | air |  |
| 10 | 14.328 | 1.1 | 1.90043 / 37.4 | element 5 |
| 11 | 9.867 | 8.2 | 1.4971 / 81.6 | element 6 |
| 12 | 193.67 | d12 | air | asphere |
| 13 | 89.175 | 0.7 | 1.67003 / 47.2 | element 7 |
| 14 | 18.211 | 1.3 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | infinity | 3.29 | air |  |
| 17 | -430.822 | 3 | 1.52996 / 55.8 | element 8, asphere |
| 18 | -154.517 | 0.27 | air | asphere |
| 19 | -131.167 | 3.97 | 1.6968 / 55.5 | element 9 |
| 20 | -60.117 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -1.11604E-05 | 3.92586E-08 | -4.74596E-11 | 2.79045E-14 | -6.76729E-17 |
| 4 | 0 | -1.58549E-05 | 4.02828E-08 | -7.80026E-11 | 7.50653E-14 | -1.50788E-16 |
| 12 | 0 | 5.75528E-05 | 3.40033E-08 | -3.37062E-09 | 6.91212E-11 | -5.58378E-13 |
| 17 | 0 | -2.53825E-05 | 1.89925E-07 | -1.11554E-09 | 6.95886E-12 | -1.47603E-14 |
| 18 | 0 | -2.86938E-05 | 1.42511E-07 | -8.00607E-10 | 4.50593E-12 | -7.89411E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 27.45 | mm | 0.11 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.42 deg, position 1 | 18.9 | mm | 0.378 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 42.24 | mm | 0.169 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.48 | mm | 0.126 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.43 deg, position 2 | 21 | mm | 0.42 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 47.4 | mm | 0.19 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.65 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 16.7806), `ih_2` (calculated 20.035), `ih_3` (calculated
  21.1185): the printed height is that without distortion.
