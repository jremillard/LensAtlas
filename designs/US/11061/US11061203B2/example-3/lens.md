# Zoom lens, 12 elements, 12 to 46.83 mm, f/1.75 to 4.09

- lens: US11061203B2/example-3
- source: US11061203B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12 to 46.83
- f_number: 1.75 to 4.09
- half_field_deg: 41.84 to 12.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, and image pickup apparatus and
image pickup system including the zoom lens". It has 12 elements and 2 aspheric surfaces. The focal
length is 12 to 46.83 mm at f/1.75 to 4.09, with a half field of 41.84 to 12.93 degrees. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 12 | 1.75 | 41.84 | 49.25 | 2.84 | 3.45 | 7.85 |
| 2 | 23.11 | 2.92 | 24.94 | 26.25 | 11.75 | 22.79 | 2.6 |
| 3 | 46.83 | 4.09 | 12.93 | 3.25 | 41.36 | 16.18 | 2.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 130.772 | 2 | 1.83481 / 42.7 | element 1 |
| 2 | 19.945 | 13.31 | air |  |
| 3 | -38.918 | 1.5 | 1.48749 / 70.2 | element 2 |
| 4 | 395.016 | 0.7 | air |  |
| 5 | 58.222 | 2.5 | 1.89286 / 20.4 | element 3 |
| 6 | 225.656 | d6 | air |  |
| 7 | infinity | 1.49 | air | stop |
| 8 | 66.349 | 5.8 | 1.58313 / 59.4 | element 4, asphere |
| 9 | -44.241 | 0.81 | air | asphere |
| 10 | 18.717 | 6 | 1.497 / 81.5 | element 5 |
| 11 | 181.863 | 1 | 1.51742 / 52.4 | element 6 |
| 12 | 17.32 | 5.32 | air |  |
| 13 | 70.897 | 0.9 | 1.90366 / 31.3 | element 7 |
| 14 | 23.983 | 5.8 | 1.497 / 81.5 | element 8 |
| 15 | -29.976 | d15 | air |  |
| 16 | -49.057 | 0.8 | 1.497 / 81.5 | element 9 |
| 17 | 61.321 | d17 | air |  |
| 18 | 24.244 | 6.8 | 1.83481 / 42.7 | element 10 |
| 19 | 215.169 | 1.2 | 1.68893 / 31.1 | element 11 |
| 20 | 17.656 | 1.73 | air |  |
| 21 | 25.47 | 7.3 | 1.497 / 81.5 | element 12 |
| 22 | -65.351 | d22 | air |  |
| 23 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 24 | infinity | 5.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0.34389 | -9.03806E-06 | -2.30086E-09 | 0 | 0 | 0 |
| 9 | -0.245855 | 2.77086E-07 | -1.22769E-08 | 1.35106E-10 | -7.26658E-13 | 1.49286E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 13.99 | mm | 0.056 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.84 deg, position 1 | 10.75 | mm | 0.215 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 23.11 | mm | 0.0924 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 8.74 | mm | 0.035 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.94 deg, position 2 | 10.75 | mm | 0.215 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 46.83 | mm | 0.187 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.74 | mm | 0.035 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.93 deg, position 3 | 10.75 | mm | 0.215 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 8.29699), `ih_2` (calculated 9.9281): the printed height is
  that without distortion.
