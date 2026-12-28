# Zoom lens, 15 elements, 4.79 to 296.57 mm, f/1.89 to 7.46

- lens: US11703669B2/example-7
- source: US11703669B2
- example: Numerical Example 7, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.79 to 296.57
- f_number: 1.89 to 7.46
- half_field_deg: 33.76 to 0.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
15 elements and 5 aspheric surfaces. The focal length is 4.79 to 296.57 mm at f/1.89 to 7.46, with a
half field of 33.76 to 0.62 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d11 | d18 | d19 | d24 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.79 | 1.89 | 33.76 | 1 | 43.24 | 5.8 | 14.41 | 14.44 |
| 2 | 16.93 | 2.52 | 10.7 | 22.12 | 22.12 | 0.2 | 11.77 | 22.68 |
| 3 | 296.57 | 7.46 | 0.62 | 43.24 | 1 | 0.2 | 33.45 | 1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.262 | 1.5 | 1.90366 / 31.3 | element 1 |
| 2 | 46.766 | 7.97 | 1.437 / 95.1 | element 2 |
| 3 | -1012.656 | 0.1 | air |  |
| 4 | 43.721 | 1.11 | 1.92286 / 18.9 | element 3 |
| 5 | 48.992 | 0.1 | air |  |
| 6 | 45.303 | 5.38 | 1.437 / 95.1 | element 4 |
| 7 | 241.89 | 0.1 | air |  |
| 8 | 34.092 | 0.87 | 1.90525 / 35 | element 5 |
| 9 | 27.95 | 0.39 | air |  |
| 10 | 29.061 | 4.67 | 1.437 / 95.1 | element 6 |
| 11 | 74.549 | d11 | air |  |
| 12 | 181.677 | 1 | 1.8061 / 40.7 | element 7, asphere |
| 13 | 8.33 | 3.66 | air | asphere |
| 14 | -74.86 | 0.9 | 1.883 / 40.8 | element 8 |
| 15 | 7.521 | 3.08 | 1.7552 / 27.5 | element 9 |
| 16 | 16.734 | 0.68 | air |  |
| 17 | 13.835 | 2.21 | 1.92286 / 18.9 | element 10 |
| 18 | 37.868 | d18 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | 27.564 | 2.55 | 1.62263 / 58.2 | element 11, asphere |
| 21 | -47.592 | 1 | air | asphere |
| 22 | 45.527 | 2.99 | 1.497 / 81.5 | element 12 |
| 23 | -27.754 | 0.73 | 1.60342 / 38 | element 13 |
| 24 | 30.453 | d24 | air |  |
| 25 | 20.583 | 0.64 | 1.7552 / 27.5 | element 14 |
| 26 | 14.624 | 5.47 | 1.4971 / 81.6 | element 15 |
| 27 | -26.636 | d27 | air | asphere |
| 28 | infinity | 1.05 | 1.51633 / 64.1 |  |
| 29 | infinity | 3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | 7.53281E-05 | -5.65843E-07 | 1.74803E-09 |
| 13 | 0 | 6.35771E-05 | 4.80151E-07 | -6.23457E-09 |
| 20 | 0 | -1.35134E-05 | 4.66395E-07 | -7.5921E-09 |
| 21 | 0 | 4.9962E-06 | 4.83769E-07 | -7.98175E-09 |
| 27 | 0 | 3.29779E-05 | 1.03803E-07 | -1.37418E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.79 | mm | 0.0192 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 18.12 | mm | 0.0725 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.76 deg, position 1 | 3.2 | mm | 0.064 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 16.93 | mm | 0.0677 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 26.36 | mm | 0.105 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.7 deg, position 2 | 3.2 | mm | 0.064 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 296.57 | mm | 1.19 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.68 | mm | 0.148 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 0.62 deg, position 3 | 3.2 | mm | 0.064 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.29238): the printed height is that without distortion.
