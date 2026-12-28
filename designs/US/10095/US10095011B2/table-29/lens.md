# Zoom lens, 19 elements, 16.48 to 48.5 mm, f/2.9

- lens: US10095011B2/table-29
- source: US10095011B2
- example: Table 29, TABLE-US-00029 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 48.5
- f_number: 2.9
- half_field_deg: 42 to 16.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 19 elements
and 3 aspheric surfaces. The focal length is 16.48 to 48.5 mm at f/2.9, with a half field of 42 to
16.3 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d23 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 2.9 | 42 | 2.828 | 21.488 | 7.37 | 37.498346 |
| 2 | 28.36 | 2.9 | 26.8 | 16.504 | 8.564 | 3.033 | 51.626862 |
| 3 | 48.5 | 2.9 | 16.3 | 32.371 | 1.105 | 1 | 68.048991 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 406.592 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 125.6 | 4.839 | 1.7725 / 49.6 | element 2 |
| 3 | 577.584 | 0.15 | air |  |
| 4 | 58.397 | 5.426 | 1.7725 / 49.6 | element 3 |
| 5 | 138.431 | d5 | air |  |
| 6 | 75.516 | 0.3 | 1.52972 / 42.7 | element 4, asphere |
| 7 | 50.739 | 1.2 | 1.883 / 40.8 | element 5 |
| 8 | 15.466 | 9.894 | air |  |
| 9 | -39.061 | 1 | 1.883 / 40.8 | element 6 |
| 10 | 57.538 | 0.794 | air |  |
| 11 | 41.03 | 5.144 | 1.59551 / 39.2 | element 7 |
| 12 | -28.936 | 1.745 | air |  |
| 13 | -19.244 | 1 | 1.72916 / 54.7 | element 8 |
| 14 | 138.052 | 3.298 | 1.84666 / 23.8 | element 9 |
| 15 | -43.608 | d15 | air |  |
| 16 | infinity | 1.5 | air | stop |
| 17 | 56.072 | 1.2 | 1.84666 / 23.8 | element 10 |
| 18 | 46.332 | 3.933 | 1.83481 / 42.7 | element 11 |
| 19 | -89.117 | 0.2 | air | asphere |
| 20 | 36.853 | 5.882 | 1.497 / 81.6 | element 12 |
| 21 | -137.734 | 2.87 | air |  |
| 22 | -35.579 | 2.376 | 1.883 / 40.8 | element 13 |
| 23 | 94.485 | d23 | air |  |
| 24 | 38.073 | 6.298 | 1.497 / 81.6 | element 14 |
| 25 | -40.292 | 1.357 | air |  |
| 26 | -5283.593 | 2 | 1.84666 / 23.8 | element 15 |
| 27 | 83.842 | 0.5 | 1.52972 / 42.7 | element 16 |
| 28 | 2085.744 | 1.997 | air | asphere |
| 29 | -63.997 | 1 | 1.90366 / 31.3 | element 17 |
| 30 | 80.442 | 6.004 | 1.497 / 81.6 | element 18 |
| 31 | -37.536 | 1 | air |  |
| 32 | -262.987 | 5.983 | 1.72 / 43.7 | element 19 |
| 33 | -39.548 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 1.8E-05 | -3.412E-08 | 1.565E-10 | -4.087E-13 | 6.846E-16 |
| 19 | 0 | -2.34E-06 | -2.348E-09 | -5.884E-12 | 3.209E-14 | 0 |
| 28 | 0 | 2.559E-05 | 7.103E-09 | 2.085E-11 | -5.084E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00029 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.5 | mm | 0.15 | printed | TABLE-US-00029 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.0 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00029 or the text next to it |
| f_2 | focal length | position 2 | 28.36 | mm | 0.113 | printed | TABLE-US-00029 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.63 | mm | 0.207 | printed | TABLE-US-00029 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.8 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00029 or the text next to it |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | TABLE-US-00029 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 68.05 | mm | 0.272 | printed | TABLE-US-00029 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 16.3 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
