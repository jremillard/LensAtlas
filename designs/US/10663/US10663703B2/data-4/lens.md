# Zoom lens, 21 elements, 28.84 to 77.8 mm, f/2.06

- lens: US10663703B2/data-4
- source: US10663703B2
- example: Numerical Data 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 77.8
- f_number: 2.06
- half_field_deg: 36.87 to 15.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
21 elements and 3 aspheric surfaces. The focal length is 28.84 to 77.8 mm at f/2.06, with a half
field of 36.87 to 15.54 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d15 | d23 | d36 |
|---|---|---|---|---|---|---|---|
| 1 | 28.84 | 2.06 | 36.87 | 3.47 | 16.63 | 7.83 | 15.28 |
| 2 | 44.96 | 2.06 | 25.7 | 18.39 | 8.99 | 3.44 | 23.29 |
| 3 | 77.8 | 2.06 | 15.54 | 35.68 | 1.85 | 1 | 33.8 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 185.69 | 2.1 | 1.89286 / 20.4 | element 1 |
| 2 | 102.616 | 5.96 | 1.59522 / 67.7 | element 2 |
| 3 | 506.983 | 0.15 | air |  |
| 4 | 60.547 | 6.61 | 1.76385 / 48.5 | element 3 |
| 5 | 145.49 | d5 | air |  |
| 6 | 196.972 | 1.4 | 1.883 / 40.8 | element 4, asphere |
| 7 | 23.897 | 8.29 | air |  |
| 8 | -66.605 | 1.1 | 1.59282 / 68.6 | element 5 |
| 9 | 27.915 | 4.65 | 1.90366 / 31.3 | element 6 |
| 10 | 94.203 | 0.5 | air |  |
| 11 | 115.549 | 8.99 | 1.72825 / 28.5 | element 7 |
| 12 | -23.106 | 1.1 | 1.883 / 40.8 | element 8 |
| 13 | -77.496 | 3.91 | air |  |
| 14 | -25.285 | 1.2 | 1.95375 / 32.3 | element 9 |
| 15 | -39.935 | d15 | air |  |
| 16 | infinity | 0.3 | air | stop |
| 17 | 57.217 | 5.76 | 1.804 / 46.6 | element 10 |
| 18 | -14821.675 | 0.15 | air |  |
| 19 | 48.154 | 8.94 | 1.7725 / 49.5 | element 11 |
| 20 | -101.713 | 5.94 | air | asphere |
| 21 | -56.728 | 1.4 | 1.85025 / 30.1 | element 12 |
| 22 | 29.702 | 7.73 | 1.497 / 81.5 | element 13 |
| 23 | 318.842 | d23 | air |  |
| 24 | 46.088 | 5.77 | 1.497 / 81.5 | element 14 |
| 25 | -2453.348 | 0.15 | air |  |
| 26 | 44.616 | 6.25 | 1.59522 / 67.7 | element 15 |
| 27 | -342.571 | 0.25 | air |  |
| 28 | 40.473 | 1.4 | 2.001 / 29.1 | element 16 |
| 29 | 33.629 | 9.25 | 1.497 / 81.5 | element 17 |
| 30 | -70.003 | 0.15 | air |  |
| 31 | 180.669 | 1.4 | 1.854 / 40.4 | element 18, asphere |
| 32 | 24.228 | 3.96 | 1.48749 / 70.2 | element 19 |
| 33 | 38.371 | 6.68 | air |  |
| 34 | -35.992 | 1.4 | 1.59522 / 67.7 | element 20 |
| 35 | 42.748 | 6.75 | 2.00069 / 25.5 | element 21 |
| 36 | -218.385 | d36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 4.39158E-06 | -9.82898E-10 | 2.69004E-12 | -1.15093E-15 | 6.67612E-18 |
| 20 | 0 | 2.9907E-06 | -2.29872E-09 | -1.18958E-12 | 3.78487E-15 | -2.25763E-18 |
| 31 | 0 | -1.47587E-05 | -1.30088E-08 | 2.79729E-11 | -7.52442E-14 | 1.40883E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.28 | mm | 0.0611 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.87 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 44.96 | mm | 0.18 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.29 | mm | 0.0932 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 25.7 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 77.8 | mm | 0.311 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 33.8 | mm | 0.135 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.54 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 21.0062), `ih_3` (calculated 22.1127): the printed height
  is that without distortion.
