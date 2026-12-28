# Zoom lens, 7 elements, 5.12 to 39.17 mm, f/3.51 to 6.24

- lens: US8625204B2/example-4
- source: US8625204B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.12 to 39.17
- f_number: 3.51 to 6.24
- half_field_deg: 33.04 to 5.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the zoom lens". It has 7 elements and 3 aspheric surfaces. The focal length is 5.12 to
39.17 mm at f/3.51 to 6.24, with a half field of 33.04 to 5.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d7 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 5.12 | 3.51 | 33.04 | 1.19 | 23.41 | 5.24 | 3.71 |
| 2 | 6.58 | 3.67 | 28.7 | 3.03 | 17.47 | 4.49 | 5.08 |
| 3 | 39.17 | 6.24 | 5.65 | 20.47 | 0.7 | 15.55 | 4.28 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.427 | 0.6 | 1.92286 / 18.9 | element 1 |
| 2 | 18.571 | 2.35 | 1.7725 / 49.6 | element 2 |
| 3 | 90.126 | d3 | air |  |
| 4 | -73.756 | 0.3 | 1.80604 / 40.8 | element 3 |
| 5 | 5.789 | 2.16 | air | asphere |
| 6 | 9.351 | 1.75 | 1.95906 / 17.5 | element 4 |
| 7 | 15.293 | d7 | air |  |
| 8 | infinity | -0.4 | air | stop |
| 9 | 4.014 | 1.52 | 1.58313 / 59.4 | element 5, asphere |
| 10 | 61.92 | 0.2 | air | asphere |
| 11 | 4.145 | 0.4 | 1.94595 / 18 | element 6 |
| 12 | 3.009 | 1.4 | air |  |
| 13 | infinity | d13 | air |  |
| 14 | 16.735 | 1.09 | 1.51633 / 64.1 | element 7 |
| 15 | -16310.269 | d15 | air |  |
| 16 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 17 | infinity | 0.97 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1.03001 | 3.35565E-04 | 1.81345E-06 | -9.10959E-09 |
| 9 | -0.78061 | 1.21611E-03 | -1.61993E-05 | 2.81257E-05 |
| 10 | -7 | 1.15353E-03 | -7.26556E-06 | 3.60647E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.12 | mm | 0.0205 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.97 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.04 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 6.58 | mm | 0.0263 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.97 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 28.7 deg, position 2 | 3.6 | mm | 0.072 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 39.17 | mm | 0.157 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.97 | mm | 0.0196 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.65 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_1` (calculated 0.976557): printed BF 0.97 against 0.977 from the table
  (rounding).
- **Doubtful values** `ih_1` (calculated 2.95397), `ih_2` (calculated 3.34745): the printed height
  is that without distortion.
