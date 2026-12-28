# Zoom lens, 13 elements, 2.6 to 76.82 mm, f/1.85 to 3.5

- lens: US8830597B2/example-1
- source: US8830597B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.6 to 76.82
- f_number: 1.85 to 3.5
- half_field_deg: 36.33 to 1.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 4 aspheric surfaces. The focal length is 2.6 to 76.82 mm
at f/1.85 to 3.5, with a half field of 36.33 to 1.68 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.6 | 1.85 | 36.33 | 0.66 | 25.05 | 6.73 | 0.97 | 7.21 |
| 2 | 20.61 | 3.07 | 6.23 | 18.92 | 6.79 | 1.44 | 6.05 | 7.4 |
| 3 | 76.82 | 3.5 | 1.68 | 25.33 | 0.38 | 0.38 | 5.99 | 8.54 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.857 | 1.2 | 1.85478 / 24.8 | element 1 |
| 2 | 23.237 | 4 | 1.63854 / 55.4 | element 2 |
| 3 | 1162.831 | 0.15 | air |  |
| 4 | 28.334 | 2.5 | 1.804 / 46.6 | element 3 |
| 5 | 133.766 | d5 | air |  |
| 6 | 6397.449 | 0.8 | 1.883 / 40.8 | element 4 |
| 7 | 6.289 | 1.9 | air |  |
| 8 | 118.048 | 0.6 | 1.83481 / 42.7 | element 5 |
| 9 | 11.645 | 1.2 | air |  |
| 10 | -18.132 | 0.6 | 1.804 / 46.6 | element 6 |
| 11 | 119.045 | 0.3 | air |  |
| 12 | 16.494 | 2 | 1.95906 / 17.5 | element 7 |
| 13 | -329.988 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 9.896 | 2.8 | 1.55332 / 71.7 | element 8, asphere |
| 16 | -23.448 | 2.6 | air | asphere |
| 17 | 15.263 | 0.6 | 2.001 / 29.1 | element 9 |
| 18 | 7.609 | 0.5 | air |  |
| 19 | 8.864 | 2.5 | 1.497 / 81.5 | element 10 |
| 20 | -11.963 | d20 | air |  |
| 21 | -2329.977 | 0.6 | 1.55332 / 71.7 | element 11, asphere |
| 22 | 6.609 | d22 | air | asphere |
| 23 | 8.155 | 2.73 | 1.59522 / 67.7 | element 12 |
| 24 | -9.26 | 0.65 | 1.84666 / 23.8 | element 13 |
| 25 | -17.795 | 1.87 | air |  |
| 26 | infinity | 1.78 | 1.544 / 60 |  |
| 27 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 15 | -0.331466 | -9.40085E-05 | 3.91165E-07 | 6.00236E-09 | 3.75997E-10 | -6.47418E-11 |
| 16 | -10.3245 | 1.37361E-04 | 3.10899E-07 | 3.75177E-09 | -3.13924E-10 | -6.89459E-11 |
| 21 | 649081 | -4.46534E-05 | 2.64254E-05 | -7.40796E-07 | -1.81608E-07 | 0 |
| 22 | -0.397997 | 1.04662E-04 | 1.91884E-05 | -1.34853E-06 | 5.06561E-07 | -8.45556E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.6 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.23 | mm | 0.0169 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.33 deg, position 1 | 1.91 | mm | 0.0382 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 20.61 | mm | 0.0824 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.23 | mm | 0.0169 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.23 deg, position 2 | 2.25 | mm | 0.045 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 76.82 | mm | 0.307 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.23 | mm | 0.0384 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.68 deg, position 3 | 2.25 | mm | 0.045 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 1.7137): the printed height is that without distortion.
