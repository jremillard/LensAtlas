# Zoom lens, 18 elements, 15.45 to 27.17 mm, f/2.88 to 2.94

- lens: US12800892B2/example-3
- source: US12800892B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.45 to 27.17
- f_number: 2.88 to 2.94
- half_field_deg: 49.36 to 37.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
18 elements and 3 aspheric surfaces. The focal length is 15.45 to 27.17 mm at f/2.88 to 2.94, with a
half field of 49.36 to 37.44 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d11 | d13 | d19 | d31 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 15.45 | 2.88 | 49.36 | 24.92 | 5.11 | 4.69 | 6.56 | 2 | 10.54 |
| 2 | 20 | 2.88 | 43.53 | 12.85 | 5.74 | 4.06 | 7.42 | 7.27 | 10.14 |
| 3 | 27.17 | 2.94 | 37.44 | 1.23 | 7.42 | 2.38 | 5.94 | 12.88 | 14.33 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.821 | 1.4 | 1.95375 / 32.3 | element 1 |
| 2 | 24.913 | 0.05 | 1.53344 / 52.7 | element 2 |
| 3 | 20.931 | 6.56 | air | asphere |
| 4 | 72.105 | 1.2 | 1.48749 / 70.2 | element 3 |
| 5 | 21.713 | 8.96 | air |  |
| 6 | -48.789 | 1.1 | 1.497 / 81.7 | element 4 |
| 7 | 41.515 | 0.44 | air |  |
| 8 | 37.589 | 6.19 | 1.90043 / 37.4 | element 5 |
| 9 | -93.472 | d9 | air |  |
| 10 | 56.409 | 2.01 | 1.90043 / 37.4 | element 6 |
| 11 | 762.938 | d11 | air |  |
| 12 | -29.371 | 0.85 | 1.804 / 46.5 | element 7 |
| 13 | -1412.49 | d13 | air |  |
| 14 | infinity | 0.32 | air | stop |
| 15 | 46.742 | 5.41 | 1.497 / 81.7 | element 8 |
| 16 | -27.837 | 0.15 | air |  |
| 17 | 65.203 | 6.69 | 1.497 / 81.7 | element 9 |
| 18 | -18.965 | 0.95 | 1.83481 / 42.7 | element 10 |
| 19 | -69.379 | d19 | air |  |
| 20 | -74.743 | 1.89 | 1.90366 / 31.3 | element 11 |
| 21 | -33.041 | 0.9 | 1.6134 / 44.3 | element 12 |
| 22 | 151.062 | 1.42 | air |  |
| 23 | 40.382 | 1.82 | 1.497 / 81.7 | element 13 |
| 24 | 67.668 | 0.25 | air |  |
| 25 | 32.853 | 6.24 | 1.497 / 81.7 | element 14 |
| 26 | -39.046 | 0.25 | air |  |
| 27 | 27.936 | 7.63 | 1.497 / 81.7 | element 15 |
| 28 | -24.955 | 1 | 1.83481 / 42.7 | element 16 |
| 29 | 28.187 | 4.54 | air |  |
| 30 | -48.034 | 1.7 | 1.58313 / 59.4 | element 17, asphere |
| 31 | -500 | d31 | air | asphere |
| 32 | -276.116 | 8.07 | 1.48749 / 70.2 | element 18 |
| 33 | -28.078 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -1.51906E-05 | 1.91375E-08 | -2.94966E-10 | 8.97817E-13 | -1.34384E-15 |
| 30 | 0 | -1.45126E-04 | 7.06611E-07 | -2.79426E-09 | 7.89144E-12 | 1.23197E-15 |
| 31 | 0 | -8.48617E-05 | 6.91573E-07 | -1.40031E-09 | -1.74538E-12 | 1.19952E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.45 | mm | 0.0618 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.54 | mm | 0.0422 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 49.36 deg, position 1 | 18 | mm | 0.36 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 10.14 | mm | 0.0406 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 43.53 deg, position 2 | 19 | mm | 0.38 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 27.17 | mm | 0.109 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.33 | mm | 0.0573 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 37.44 deg, position 3 | 20.8 | mm | 0.416 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 15.6816), `ih_2` (calculated 17.3976), `ih_3` (calculated
  19.6815): the printed height is that without distortion.
