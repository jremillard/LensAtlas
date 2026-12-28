# Zoom lens, 17 elements, 16.48 to 27.17 mm, f/2.88

- lens: US12800892B2/example-1
- source: US12800892B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 27.17
- f_number: 2.88
- half_field_deg: 47.52 to 37.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
17 elements and 3 aspheric surfaces. The focal length is 16.48 to 27.17 mm at f/2.88, with a half
field of 47.52 to 37.44 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d11 | d13 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 2.88 | 47.52 | 23.28 | 6.26 | 4.76 | 4.52 |
| 2 | 20 | 2.88 | 43.53 | 13.64 | 7.23 | 3.79 | 8.26 |
| 3 | 27.17 | 2.88 | 37.44 | 1.33 | 8.47 | 2.54 | 15.96 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.348 | 1.4 | 1.95375 / 32.3 | element 1 |
| 2 | 23.448 | 0.05 | 1.53344 / 52.7 | element 2 |
| 3 | 20.527 | 6.84 | air | asphere |
| 4 | 79.576 | 1.2 | 1.48749 / 70.2 | element 3 |
| 5 | 23.135 | 8.51 | air |  |
| 6 | -45.566 | 1.1 | 1.497 / 81.7 | element 4 |
| 7 | 54.458 | 0.12 | air |  |
| 8 | 41.235 | 6.1 | 1.90043 / 37.4 | element 5 |
| 9 | -79.023 | d9 | air |  |
| 10 | 48.326 | 2.05 | 1.7725 / 49.6 | element 6 |
| 11 | 167.459 | d11 | air |  |
| 12 | -27.423 | 0.85 | 1.60311 / 60.6 | element 7 |
| 13 | infinity | d13 | air |  |
| 14 | infinity | 0.84 | air | stop |
| 15 | 65.416 | 5.06 | 1.497 / 81.7 | element 8 |
| 16 | -27.205 | 0.15 | air |  |
| 17 | 41.064 | 7.35 | 1.497 / 81.7 | element 9 |
| 18 | -19.198 | 0.95 | 1.83481 / 42.7 | element 10 |
| 19 | -81.206 | 5.25 | air |  |
| 20 | -64.814 | 2.07 | 1.90366 / 31.3 | element 11 |
| 21 | -28.769 | 0.9 | 1.6134 / 44.3 | element 12 |
| 22 | 108.154 | 1.82 | air |  |
| 23 | 31.407 | 7.09 | 1.497 / 81.7 | element 13 |
| 24 | -31.407 | 0.25 | air |  |
| 25 | 30.238 | 7.77 | 1.53775 / 74.7 | element 14 |
| 26 | -22.679 | 1 | 1.83481 / 42.7 | element 15 |
| 27 | 29.093 | 3.93 | air |  |
| 28 | -69.646 | 1.7 | 1.58283 / 59.5 | element 16, asphere |
| 29 | -1000 | d29 | air | asphere |
| 30 | -104.423 | 6.93 | 1.48749 / 70.2 | element 17 |
| 31 | -28.354 | 10.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -1.09451E-05 | 4.50666E-10 | -1.50489E-10 | 4.7324E-13 | -9.51176E-16 |
| 28 | 0 | -9.63028E-05 | 7.20183E-08 | 1.667E-09 | -1.33893E-11 | 3.80428E-14 |
| 29 | 0 | -4.66095E-05 | 1.56445E-07 | 1.63379E-09 | -1.04456E-11 | 2.08882E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.24 | mm | 0.041 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 47.52 deg, position 1 | 18 | mm | 0.36 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 10.24 | mm | 0.041 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 43.53 deg, position 2 | 19 | mm | 0.38 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 27.17 | mm | 0.109 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 10.24 | mm | 0.041 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 37.44 deg, position 3 | 20.8 | mm | 0.416 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 15.8198), `ih_2` (calculated 17.3406), `ih_3` (calculated
  19.596): the printed height is that without distortion.
