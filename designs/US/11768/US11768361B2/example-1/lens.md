# Zoom lens, 21 elements, 24.3 to 294.97 mm, f/4.12 to 6.49

- lens: US11768361B2/example-1
- source: US11768361B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.3 to 294.97
- f_number: 4.12 to 6.49
- half_field_deg: 37.76 to 4.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image capturing apparatus". It
has 21 elements and 2 aspheric surfaces. The focal length is 24.3 to 294.97 mm at f/4.12 to 6.49,
with a half field of 37.76 to 4.19 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d24 | d29 | d32 | d36 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.3 | 4.12 | 37.76 | 0.99 | 25.32 | 10.75 | 12.19 | 9 | 12.23 |
| 2 | 85.03 | 5.4 | 14.28 | 33.28 | 11.82 | 4.24 | 7 | 14.19 | 47.13 |
| 3 | 294.97 | 6.49 | 4.19 | 72.72 | 2.35 | 1 | 1.5 | 19.69 | 64.46 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.147 | 2.4 | 1.90366 / 31.3 | element 1 |
| 2 | 71.272 | 8.23 | 1.497 / 81.5 | element 2 |
| 3 | -7459.449 | 0.15 | air |  |
| 4 | 82.892 | 6.55 | 1.497 / 81.5 | element 3 |
| 5 | 1699.73 | d5 | air |  |
| 6 | -25607.668 | 1.75 | 1.8515 / 40.8 | element 4 |
| 7 | 24.93 | 4.73 | air |  |
| 8 | -161.592 | 1.4 | 1.53775 / 74.7 | element 5 |
| 9 | 24.23 | 3.97 | 1.89286 / 20.4 | element 6 |
| 10 | 99.056 | 2.16 | air |  |
| 11 | -53.039 | 1.2 | 1.76385 / 48.5 | element 7 |
| 12 | -1213.107 | d12 | air |  |
| 13 | infinity | 0.4 | air | stop |
| 14 | 32.991 | 3.12 | 1.57501 / 41.5 | element 8 |
| 15 | -122.831 | 0.2 | air |  |
| 16 | 36.54 | 3.6 | 1.61293 / 37 | element 9 |
| 17 | -48.962 | 1 | 1.95375 / 32.3 | element 10 |
| 18 | 45.085 | 1.09 | air |  |
| 19 | 49.738 | 1 | 1.95375 / 32.3 | element 11 |
| 20 | 22.552 | 3.8 | 1.71999 / 50.2 | element 12 |
| 21 | -82.995 | 2.11 | air |  |
| 22 | -25.563 | 2.91 | 1.95375 / 32.3 | element 13 |
| 23 | -14.773 | 1 | 1.834 / 37.2 | element 14 |
| 24 | -118.315 | d24 | air |  |
| 25 | 60.756 | 4.29 | 1.58313 / 59.4 | element 15, asphere |
| 26 | -39.177 | 1.52 | air | asphere |
| 27 | 29373.826 | 1.3 | 1.85478 / 24.8 | element 16 |
| 28 | 74.143 | 9.06 | 1.497 / 81.5 | element 17 |
| 29 | -26.28 | d29 | air |  |
| 30 | 77.159 | 2.67 | 2.00069 / 25.5 | element 18 |
| 31 | -495.414 | 1.35 | 1.8919 / 37.1 | element 19 |
| 32 | 29.373 | d32 | air |  |
| 33 | -35.391 | 1.5 | 1.8919 / 37.1 | element 20 |
| 34 | -357.011 | 0.15 | air |  |
| 35 | 229.921 | 3.11 | 1.89286 / 20.4 | element 21 |
| 36 | -87.477 | d36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 25 | 0 | -3.15382E-06 | 8.92401E-08 | -2.62557E-10 | 2.43136E-12 | 1.92085E-15 |
| 26 | 0 | 1.94447E-05 | 8.00656E-08 | -7.14666E-11 | 9.56772E-13 | 8.59893E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.3 | mm | 0.0972 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.23 | mm | 0.0489 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.76 deg, position 1 | 18.82 | mm | 0.376 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 85.03 | mm | 0.34 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.13 | mm | 0.189 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.28 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 294.97 | mm | 1.18 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.46 | mm | 0.258 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.19 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 16.6944), `ih_2` (calculated 22.4843), `ih_3` (calculated
  22.4322): the printed height is that without distortion.
