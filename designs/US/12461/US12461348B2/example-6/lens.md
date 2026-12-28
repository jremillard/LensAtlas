# Zoom lens, 17 elements, 10.3 to 19.8 mm, f/2.89 to 4.12

- lens: US12461348B2/example-6
- source: US12461348B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 19.8
- f_number: 2.89 to 4.12
- half_field_deg: 61.76 to 47.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 17 elements and 5 aspheric surfaces. The focal length is 10.3 to 19.8 mm at f/2.89
to 4.12, with a half field of 61.76 to 47.54 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d10 | d12 | d14 | d27 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 2.89 | 61.76 | 24.44 | 2.17 | 3.85 | 2.01 | 7.87 | 1.19 |
| 2 | 15.22 | 3.5 | 54.87 | 9.22 | 2.34 | 4.2 | 1.49 | 7.76 | 9.69 |
| 3 | 19.8 | 4.12 | 47.54 | 2.28 | 2.1 | 4.93 | 1 | 7.66 | 17.64 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.245 | 2 | 1.7645 / 49.1 | element 1, asphere |
| 2 | 18.26 | 13.76 | air | asphere |
| 3 | 36.879 | 1 | 1.95375 / 32.3 | element 2 |
| 4 | 18 | 10.79 | air |  |
| 5 | 53.599 | 1 | 1.497 / 81.5 | element 3 |
| 6 | 21.569 | 8.03 | air |  |
| 7 | -31.559 | 0.8 | 1.43875 / 94.7 | element 4 |
| 8 | 31.309 | 4.96 | 1.883 / 40.8 | element 5 |
| 9 | -94.449 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 53.95 | 1.5 | 1.66565 / 35.6 | element 6 |
| 12 | -175.277 | d12 | air |  |
| 13 | 268.814 | 0.8 | 1.61772 / 49.8 | element 7 |
| 14 | 56.472 | d14 | air |  |
| 15 | 22.881 | 0.5 | 1.963 / 24.1 | element 8 |
| 16 | 10.376 | 5.45 | 1.90043 / 37.4 | element 9 |
| 17 | 94.514 | 0.58 | air |  |
| 18 | -137.963 | 0.5 | 1.95375 / 32.3 | element 10 |
| 19 | 10.86 | 3.42 | 1.86966 / 20 | element 11 |
| 20 | 34.673 | 0.1 | air |  |
| 21 | 17.287 | 5.79 | 1.43875 / 94.7 | element 12 |
| 22 | -61.411 | 0.1 | air | asphere |
| 23 | 16.219 | 0.5 | 2.0509 / 26.9 | element 13 |
| 24 | 11.08 | 8.94 | 1.43875 / 94.7 | element 14 |
| 25 | -31.009 | 0.5 | air |  |
| 26 | 20.448 | 1 | 1.83481 / 42.7 | element 15 |
| 27 | 15.8 | d27 | air |  |
| 28 | -15.305 | 1.2 | 1.854 / 40.4 | element 16, asphere |
| 29 | -22.734 | d29 | air | asphere |
| 30 | -116.151 | 6.84 | 1.497 / 81.5 | element 17 |
| 31 | -29.679 | 11.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.92202E-08 | -2.69648E-08 | 6.09684E-11 | -7.05373E-14 | 4.15238E-17 | -1.05285E-20 |
| 2 | -0.862038 | 8.10669E-06 | -3.15674E-08 | -3.37489E-11 | 3.31967E-13 | -5.81678E-16 | 3.32304E-19 |
| 22 | 0 | 2.2358E-05 | -1.4342E-07 | 1.13126E-09 | -2.96786E-11 | 1.87767E-13 | 0 |
| 28 | 0 | 1.89068E-04 | -1.82499E-06 | 8.70129E-09 | -5.29084E-11 | 3.77732E-13 | 0 |
| 29 | 0 | 1.81235E-04 | -1.41031E-06 | 3.38789E-09 | 1.58728E-11 | -5.28155E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.35 | mm | 0.0454 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 61.76 deg, position 1 | 19.18 | mm | 0.384 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 15.22 | mm | 0.0609 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 11.35 | mm | 0.0454 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 54.87 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 19.8 | mm | 0.0792 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 11.35 | mm | 0.0454 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 47.54 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 17.2649), `ih_2` (calculated 21.0321): the printed height
  is that without distortion.
