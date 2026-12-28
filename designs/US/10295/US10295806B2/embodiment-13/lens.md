# Zoom lens, 23 elements, 10 to 25 mm, f/4

- lens: US10295806B2/embodiment-13
- source: US10295806B2
- example: Numerical Embodiment 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 25
- f_number: 4
- half_field_deg: 57.26 to 31.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 23 elements and 3 aspheric surfaces. The focal length is 10 to 25 mm at
f/4, with a half field of 57.26 to 31.88 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d16 | d23 | d26 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 4 | 57.26 | 1 | 26.97 | 10.7 | 1.3 |
| 2 | 15.33 | 4 | 45.41 | 13.5 | 14.47 | 6.04 | 5.96 |
| 3 | 25 | 4 | 31.88 | 26.01 | 1.96 | 0.96 | 11.04 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.875 | 2.35 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 22.905 | 16.18 | air |  |
| 3 | 64.613 | 1.9 | 1.58313 / 59.4 | element 2 |
| 4 | 19.323 | 9.47 | air | asphere |
| 5 | 147.352 | 1.9 | 1.6968 / 55.5 | element 3 |
| 6 | 37.841 | 5.03 | air |  |
| 7 | 51.441 | 1.9 | 1.59522 / 67.7 | element 4 |
| 8 | 28.629 | 8.53 | 1.6727 / 32.1 | element 5 |
| 9 | -250.401 | 1.18 | air |  |
| 10 | 80.712 | 5.39 | 1.62041 / 60.3 | element 6 |
| 11 | -199.467 | 4.62 | air |  |
| 12 | 605.988 | 1.5 | 1.85478 / 24.8 | element 7 |
| 13 | 26.482 | 5.16 | 1.497 / 81.5 | element 8 |
| 14 | 142.077 | 0.2 | air |  |
| 15 | 51.952 | 7.04 | 1.76385 / 48.5 | element 9 |
| 16 | -51.034 | d16 | air |  |
| 17 | 410.168 | 1 | 1.883 / 40.8 | element 10 |
| 18 | 19.46 | 3.25 | air |  |
| 19 | -103.953 | 1 | 1.7725 / 49.6 | element 11 |
| 20 | 86.083 | 1 | air |  |
| 21 | 37.125 | 1 | 1.497 / 81.5 | element 12 |
| 22 | 31.52 | 2.48 | 1.85478 / 24.8 | element 13 |
| 23 | 445.525 | d23 | air |  |
| 24 | infinity | 1.41 | air | stop |
| 25 | 86.927 | 2.5 | 1.6968 / 55.5 | element 14 |
| 26 | -754.927 | d26 | air |  |
| 27 | 27.82 | 1.15 | 1.95375 / 32.3 | element 15 |
| 28 | 17.29 | 0.16 | air |  |
| 29 | 17.185 | 5.31 | 1.48749 / 70.2 | element 16 |
| 30 | -35.18 | d30 | air |  |
| 31 | -39.396 | 1.15 | 1.883 / 40.8 | element 17 |
| 32 | 31.057 | 5.12 | 1.84666 / 23.8 | element 18 |
| 33 | -58.946 | 14.36 | air |  |
| 34 | 51.155 | 4.96 | 1.48749 / 70.2 | element 19 |
| 35 | -47.333 | 0.2 | air |  |
| 36 | -149.89 | 1.3 | 1.95375 / 32.3 | element 20 |
| 37 | 19.099 | 6.12 | 1.497 / 81.5 | element 21 |
| 38 | -276.992 | 6.54 | air |  |
| 39 | 130.257 | 10.23 | 1.497 / 81.5 | element 22 |
| 40 | -20.271 | 2 | 2.001 / 29.1 | element 23 |
| 41 | -25.872 | 40.83 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -5.20252 | 6.93162E-06 | -3.48364E-09 | 1.15224E-12 |
| 4 | -0.892189 | 9.47333E-06 | 1.43616E-08 | -6.89888E-11 |
| 41 | 0.265127 | 2.18668E-06 | -9.56049E-10 | 4.40037E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.83 | mm | 0.163 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 57.26 deg, position 1 | 15.55 | mm | 0.311 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 15.33 | mm | 0.0613 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40.83 | mm | 0.163 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 45.41 deg, position 2 | 15.55 | mm | 0.311 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 25 | mm | 0.1 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 40.83 | mm | 0.163 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 31.88 deg, position 3 | 15.55 | mm | 0.311 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 14.7418), `ih_2` (calculated 16.0407), `ih_3` (calculated
  16.2708): the printed height is that without distortion.
