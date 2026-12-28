# Zoom lens, 18 elements, 24.7 to 67.88 mm, f/2.91

- lens: US8736971B2/example-1
- source: US8736971B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 67.88
- f_number: 2.91
- half_field_deg: 41.22 to 17.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 18 elements and 4 aspheric surfaces. The focal length is 24.7 to 67.88
mm at f/2.91, with a half field of 41.22 to 17.68 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d16 | d25 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 24.7 | 2.91 | 41.22 | 2.74 | 13.37 | 8.39 | 38.09 |
| 2 | 34.8 | 2.91 | 31.87 | 11.28 | 7.7 | 4.61 | 46.23 |
| 3 | 67.88 | 2.91 | 17.68 | 28.55 | 0.23 | 0.73 | 63.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 216.045 | 2.1 | 1.92286 / 18.9 | element 1 |
| 2 | 84.115 | 5.93 | 1.83481 / 42.7 | element 2 |
| 3 | 332.605 | 0.15 | air |  |
| 4 | 52.943 | 6.27 | 1.83481 / 42.7 | element 3 |
| 5 | 121.076 | d5 | air |  |
| 6 | 88.86 | 0.05 | 1.52421 / 51.4 | element 4, asphere |
| 7 | 63.222 | 1.45 | 1.883 / 40.8 | element 5 |
| 8 | 15.982 | 8.56 | air |  |
| 9 | -43.31 | 1.15 | 1.59522 / 67.7 | element 6 |
| 10 | 21.252 | 4.07 | 1.883 / 40.8 | element 7 |
| 11 | 62.227 | 1.16 | air |  |
| 12 | 103.049 | 3.77 | 1.5927 / 35.3 | element 8 |
| 13 | -56.438 | 1.67 | air |  |
| 14 | -24.379 | 1.15 | 1.72916 / 54.7 | element 9 |
| 15 | 253.018 | 2.8 | 1.84666 / 23.9 | element 10 |
| 16 | -61.103 | d16 | air |  |
| 17 | infinity | 1.9 | air |  |
| 18 | infinity | 0 | air | stop |
| 19 | 27.371 | 1.45 | 1.91082 / 35.3 | element 11 |
| 20 | 22.146 | 11.86 | 1.497 / 81.5 | element 12 |
| 21 | -50.936 | 0.2 | air |  |
| 22 | 48.675 | 2.3 | 1.59522 / 67.7 | element 13, asphere |
| 23 | 80.867 | 4.31 | air |  |
| 24 | -39.283 | 1.4 | 1.83481 / 42.7 | element 14 |
| 25 | -167.482 | d25 | air |  |
| 26 | 32.964 | 8.16 | 1.43875 / 94.9 | element 15 |
| 27 | -58.829 | 0.15 | air |  |
| 28 | 39.932 | 6.23 | 1.497 / 81.5 | element 16 |
| 29 | -78.274 | 1.94 | air |  |
| 30 | -58.014 | 2.81 | 1.85006 / 40.2 | element 17, asphere |
| 31 | 62.716 | 2.64 | air | asphere |
| 32 | 310.584 | 3.89 | 1.497 / 81.5 | element 18 |
| 33 | -56.805 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 1.07504E-05 | -1.68182E-08 | 5.19696E-11 | -1.28132E-13 | 1.92909E-16 |
| 22 | 0 | -5.10421E-06 | -1.20819E-08 | 3.26627E-11 | -2.21138E-13 | 1.55087E-16 |
| 30 | 0 | 2.20799E-05 | -1.49034E-07 | 4.35698E-10 | -6.2432E-13 | 1.78997E-16 |
| 31 | 0 | 3.71266E-05 | -1.32679E-07 | 3.36842E-10 | -2.39584E-13 | -4.74998E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.09 | mm | 0.152 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.22 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 34.8 | mm | 0.139 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 31.87 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.23 | mm | 0.185 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 67.88 | mm | 0.272 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.68 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 63.2 | mm | 0.253 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, back
  focus.
- **Doubtful value** `ih_1` (calculated 20.9553): the printed height is that without distortion.
