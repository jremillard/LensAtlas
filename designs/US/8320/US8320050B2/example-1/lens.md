# Zoom lens, 12 elements, 17.64 to 39.05 mm, f/2.64 to 4.1

- lens: US8320050B2/example-1
- source: US8320050B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.64 to 39.05
- f_number: 2.64 to 4.1
- half_field_deg: 50.8 to 28.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 4 aspheric surfaces. The focal length is 17.64 to 39.05
mm at f/2.64 to 4.1, with a half field of 50.8 to 28.99 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d13 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 17.64 | 2.64 | 50.8 | 17.73 | 1.24 | 11.79 | 39.97 |
| 2 | 23 | 3.04 | 43.25 | 9.75 | 1.26 | 8.5 | 48.7 |
| 3 | 39.05 | 4.1 | 28.99 | 1.06 | 5.84 | 0.92 | 64.95 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.814 | 3.5 | 1.58313 / 59.4 | element 1 |
| 2 | 12.15 | 12.84 | air | asphere |
| 3 | 82.577 | 1.07 | 1.83481 / 42.7 | element 2, asphere |
| 4 | 24.728 | 1.76 | air |  |
| 5 | 24.951 | 7.72 | 1.64769 / 33.8 | element 3 |
| 6 | -84.939 | 4.7 | air |  |
| 7 | -48.11 | 1.8 | 1.741 / 52.6 | element 4, asphere |
| 8 | 791.37 | d8 | air |  |
| 9 | 31.901 | 0.89 | 1.90366 / 31.3 | element 5 |
| 10 | 19.866 | 5.77 | 1.497 / 81.5 | element 6 |
| 11 | -50.208 | 0.15 | air |  |
| 12 | 37.448 | 2.95 | 1.6779 / 55.3 | element 7 |
| 13 | -166.162 | d13 | air |  |
| 14 | infinity | 1.46 | air | stop |
| 15 | -55.849 | 0.9 | 1.60311 / 60.6 | element 8 |
| 16 | 19.715 | 1.73 | 1.80809 / 22.8 | element 9 |
| 17 | 26.931 | d17 | air |  |
| 18 | 21.636 | 6.77 | 1.59282 / 68.6 | element 10 |
| 19 | -31.62 | 0.2 | air |  |
| 20 | -76.613 | 0.84 | 1.854 / 40.4 | element 11, asphere |
| 21 | 16.324 | 8.88 | 1.48749 / 70.2 | element 12 |
| 22 | -37.172 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.573958 | -3.31917E-06 | -2.25126E-08 | -3.99746E-11 | 0 |
| 3 | 0 | -1.96859E-06 | -1.73017E-08 | 5.23762E-11 | -1.1522E-15 |
| 7 | 0 | 3.98392E-06 | 7.81336E-09 | -6.88826E-11 | 0 |
| 20 | 0 | -1.71627E-05 | -1.36689E-08 | -3.49811E-11 | 3.08747E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.64 | mm | 0.0706 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.97 | mm | 0.16 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 50.8 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 23 | mm | 0.092 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 43.25 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.7 | mm | 0.195 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 39.05 | mm | 0.156 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.95 | mm | 0.26 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 28.99 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, back focus.
- **Doubtful values** `ih_1` (calculated 19.8478), `ih_2` (calculated 20.8186): the printed height
  is that without distortion.
