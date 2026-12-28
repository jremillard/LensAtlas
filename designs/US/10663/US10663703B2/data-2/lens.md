# Zoom lens, 19 elements, 28.91 to 67.89 mm, f/2.05 to 2.06

- lens: US10663703B2/data-2
- source: US10663703B2
- example: Numerical Data 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.91 to 67.89
- f_number: 2.05 to 2.06
- half_field_deg: 36.81 to 17.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
19 elements and 5 aspheric surfaces. The focal length is 28.91 to 67.89 mm at f/2.05 to 2.06, with a
half field of 36.81 to 17.68 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 28.91 | 2.05 | 36.81 | 3.86 | 14.92 | 5.66 | 19.57 |
| 2 | 42.97 | 2.05 | 26.72 | 16.61 | 8.44 | 2.61 | 25.9 |
| 3 | 67.89 | 2.06 | 17.68 | 29.64 | 2.27 | 0.95 | 33.38 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.047 | 2.1 | 1.8081 / 22.8 | element 1 |
| 2 | 68.781 | 8.93 | 1.72916 / 54.7 | element 2 |
| 3 | 223.676 | 0.15 | air |  |
| 4 | 58.98 | 8.28 | 1.7725 / 49.6 | element 3 |
| 5 | 159.657 | d5 | air |  |
| 6 | 176.499 | 1.5 | 1.76902 / 49.3 | element 4, asphere |
| 7 | 20.208 | 9.19 | air |  |
| 8 | -63.499 | 0.9 | 1.76385 / 48.5 | element 5 |
| 9 | 24.792 | 8.37 | 1.85478 / 24.8 | element 6 |
| 10 | -55.595 | 1.57 | air |  |
| 11 | -41.903 | 5.18 | 1.48749 / 70.2 | element 7 |
| 12 | -19.594 | 1.2 | 1.883 / 40.8 | element 8 |
| 13 | -74.922 | d13 | air | asphere |
| 14 | infinity | 0.3 | air | stop |
| 15 | 64.431 | 4.46 | 1.72916 / 54.7 | element 9 |
| 16 | infinity | 0.15 | air |  |
| 17 | 40.646 | 8.99 | 1.804 / 46.6 | element 10 |
| 18 | -88.16 | 4.14 | air | asphere |
| 19 | -47.78 | 1.5 | 1.738 / 32.3 | element 11 |
| 20 | 25.016 | 7.71 | 1.497 / 81.5 | element 12 |
| 21 | 248.46 | d21 | air |  |
| 22 | 33.078 | 6.71 | 1.43875 / 94.7 | element 13 |
| 23 | -469.348 | 0.15 | air |  |
| 24 | 40.254 | 6.46 | 1.59522 / 67.7 | element 14 |
| 25 | -101.746 | 0.3 | air |  |
| 26 | 59.526 | 4.51 | 1.497 / 81.5 | element 15 |
| 27 | -177.956 | 1 | 1.8061 / 33.3 | element 16 |
| 28 | 44.079 | 4.23 | air |  |
| 29 | -1000 | 3 | 1.854 / 40.4 | element 17, asphere |
| 30 | 109.178 | 3.26 | air | asphere |
| 31 | -45.198 | 1.2 | 1.48749 / 70.2 | element 18 |
| 32 | 45.131 | 6.42 | 2.001 / 29.1 | element 19 |
| 33 | -169.151 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 4.40628E-06 | -2.80374E-09 | 3.12113E-12 | 2.43107E-15 | -2.17038E-18 |
| 13 | 0 | -2.3614E-06 | -1.08356E-09 | -1.99552E-11 | 1.00829E-13 | -1.77388E-16 |
| 18 | 0 | 2.15576E-06 | -2.33619E-09 | -1.8204E-12 | -1.99976E-16 | 4.53234E-18 |
| 29 | 0 | -4.82313E-05 | 1.54634E-08 | 3.00393E-10 | -1.04531E-12 | 1.51938E-15 |
| 30 | 0 | -2.82244E-05 | 5.87972E-08 | 2.35247E-10 | -8.07024E-13 | 9.5668E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.91 | mm | 0.116 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 19.57 | mm | 0.0783 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.81 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 42.97 | mm | 0.172 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.9 | mm | 0.104 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.72 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 67.89 | mm | 0.272 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 33.38 | mm | 0.134 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.68 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_3` (calculated 22.2026): the printed height is that without distortion.
