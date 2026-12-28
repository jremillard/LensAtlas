# Zoom lens, 19 elements, 24.72 to 82.45 mm, f/2.88 to 2.91

- lens: US12663625B2/example-3
- source: US12663625B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 82.45
- f_number: 2.88 to 2.91
- half_field_deg: 38.82 to 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
19 elements and 4 aspheric surfaces. The focal length is 24.72 to 82.45 mm at f/2.88 to 2.91, with a
half field of 38.82 to 14.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d28 | d30 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 2.88 | 38.82 | 0.8 | 21.61 | 4.81 | 1.34 | 17 | 14.27 |
| 2 | 53.92 | 2.89 | 21.86 | 19.01 | 6.57 | 1.88 | 2.41 | 15.93 | 29.48 |
| 3 | 82.45 | 2.91 | 14.7 | 31.86 | 2.39 | 1 | 1.33 | 17.01 | 37.13 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 152.533 | 2.1 | 1.85478 / 24.8 | element 1 |
| 2 | 76.488 | 7.08 | 1.72916 / 54.7 | element 2 |
| 3 | 437.436 | 0.15 | air |  |
| 4 | 64.426 | 6.94 | 1.59522 / 67.7 | element 3 |
| 5 | 320.856 | d5 | air |  |
| 6 | 118.74 | 1.3 | 1.883 / 40.8 | element 4 |
| 7 | 20.935 | 7.01 | air |  |
| 8 | -153.37 | 1.1 | 1.59522 / 67.7 | element 5 |
| 9 | 23.941 | 4.78 | 1.85478 / 24.8 | element 6 |
| 10 | 172.857 | 3.02 | air |  |
| 11 | -52.005 | 4.25 | 1.65412 / 39.7 | element 7 |
| 12 | -18.51 | 1.05 | 1.76385 / 48.5 | element 8 |
| 13 | -131.986 | d13 | air | asphere |
| 14 | infinity | 0.4 | air | stop |
| 15 | 39.037 | 3.19 | 2.001 / 29.1 | element 9 |
| 16 | 161.719 | 0.8 | air |  |
| 17 | 41.765 | 1.1 | 1.883 / 40.8 | element 10 |
| 18 | 21.877 | 7.16 | 1.59522 / 67.7 | element 11 |
| 19 | -97.732 | 4.17 | air |  |
| 20 | -27.225 | 1.05 | 1.77047 / 29.7 | element 12, asphere |
| 21 | 43.734 | 4.04 | 1.497 / 81.5 | element 13 |
| 22 | -123.349 | d22 | air |  |
| 23 | 32.127 | 7.1 | 1.59522 / 67.7 | element 14 |
| 24 | -78.95 | 0.35 | air |  |
| 25 | 32.419 | 6.02 | 1.59522 / 67.7 | element 15 |
| 26 | -99.887 | 0.15 | air |  |
| 27 | -3567.913 | 1.7 | 1.854 / 40.4 | element 16, asphere |
| 28 | 119.308 | d28 | air | asphere |
| 29 | 58.951 | 0.9 | 1.804 / 46.5 | element 17 |
| 30 | 26.867 | d30 | air |  |
| 31 | -82.113 | 1.4 | 1.6134 / 44.3 | element 18 |
| 32 | 39.149 | 5.72 | 2.0033 / 28.3 | element 19 |
| 33 | 604.811 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 13 | 0 | -1.53438E-06 | -1.13111E-09 | 1.92582E-11 | -2.79764E-13 | 8.44208E-16 |
| 20 | 0 | 7.37287E-06 | 1.05231E-08 | 1.68381E-12 | -1.62659E-13 | 4.08281E-16 |
| 27 | 0 | 4.07939E-06 | -4.35164E-08 | -1.70565E-10 | 8.77481E-13 | -1.05477E-15 |
| 28 | 0 | 2.95653E-05 | -2.84201E-08 | -2.18521E-10 | 1.04036E-12 | -1.39448E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.27 | mm | 0.0571 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.82 deg, position 1 | 19.89 | mm | 0.398 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 53.92 | mm | 0.216 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 29.48 | mm | 0.118 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.86 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 82.45 | mm | 0.33 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.13 | mm | 0.149 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.7 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 18.367), `ih_2` (calculated 22.409), `ih_3` (calculated
  22.6151): the printed height is that without distortion.
