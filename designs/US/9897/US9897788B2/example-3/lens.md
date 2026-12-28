# Zoom lens, 11 elements, 11.33 mm, f/4.1 to 3.97

- lens: US9897788B2/example-3
- source: US9897788B2
- example: Numerical Example 3, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 11.33
- f_number: 4.1 to 3.97
- half_field_deg: 50.33 to 50.34
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup apparatus, and
optical device". It has 11 elements and 3 aspheric surfaces. The focal length is 11.33 mm at f/4.1
to 3.97, with a half field of 50.33 to 50.34 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d6 | d15 | d17 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 11.33 | 4.1 | 50.33 | 13 | 21.99 | 1.3 | 8.13 | 9 |
| 2 | 16 | 4.81 | 40.49 | 13 | 11.32 | 1.49 | 5.89 | 16.86 |
| 3 | 21.4 | 5.72 | 32.55 | 13 | 5.23 | 1.64 | 6.21 | 22.96 |
| 4 | 11.33 | 3.97 | 50.34 | 11.28 | 21.99 | 1.3 | 2.42 | 14.71 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.602 | 2 | 1.76385 / 48.5 | element 1, asphere |
| 2 | 11.887 | d2 | air | asphere |
| 3 | -55.975 | 1 | 1.72916 / 54.7 | element 2 |
| 4 | 17.825 | 3.37 | air |  |
| 5 | 28.168 | 4.51 | 1.90366 / 31.3 | element 3 |
| 6 | infinity | d6 | air |  |
| 7 | infinity | 0.4 | air | stop |
| 8 | 11.67 | 4.65 | 1.42407 / 66.1 | element 4 |
| 9 | -11.71 | 1 | 1.6968 / 55.5 | element 5 |
| 10 | -901.269 | 0.2 | air |  |
| 11 | 13.311 | 3.92 | 1.497 / 81.5 | element 6 |
| 12 | -20.012 | 0.81 | air |  |
| 13 | 50.39 | 3.51 | 1.59522 / 67.7 | element 7 |
| 14 | -10.957 | 0.8 | 1.85135 / 40.1 | element 8 |
| 15 | -37.485 | d15 | air | asphere |
| 16 | -25.311 | 0.8 | 1.83481 / 42.7 | element 9 |
| 17 | 24.653 | d17 | air |  |
| 18 | -70.258 | 7.06 | 1.53172 / 48.8 | element 10 |
| 19 | -9.943 | 1.1 | 1.883 / 40.8 | element 11 |
| 20 | -18.019 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.00391E-05 | -2.60052E-08 | -3.69546E-11 | 1.1026E-13 |
| 2 | -0.512028 | 3.33543E-05 | 1.0997E-07 | 6.82204E-10 | -2.76427E-12 |
| 15 | 0 | 2.18797E-04 | 2.23195E-06 | -3.26024E-08 | 1.10549E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.33 | mm | 0.0453 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 50.33 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 16.86 | mm | 0.0674 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 40.49 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 21.4 | mm | 0.0856 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 22.96 | mm | 0.0918 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 32.55 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| f_4 | focal length | position 4 | 11.33 | mm | 0.0453 | printed | TABLE-US-00004 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 14.71 | mm | 0.0588 | printed | TABLE-US-00004 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 50.34 deg, position 4 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 13.1438), `ih_4` (calculated 12.5028): the printed height
  is that without distortion.
