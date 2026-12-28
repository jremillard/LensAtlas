# Zoom lens, 21 elements, 24.7 to 68.25 mm, f/2.91

- lens: US8736971B2/example-2
- source: US8736971B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 68.25
- f_number: 2.91
- half_field_deg: 41.22 to 17.59
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 21 elements and 4 aspheric surfaces. The focal length is 24.7 to 68.25
mm at f/2.91, with a half field of 41.22 to 17.59 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d16 | d25 | d28 | d35 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.7 | 2.91 | 41.22 | 3.21 | 17.09 | 0.69 | 9.31 | 38.42 |
| 2 | 34.91 | 2.91 | 31.79 | 15.77 | 9.94 | 4.3 | 5.71 | 42.01 |
| 3 | 68.25 | 2.91 | 17.59 | 40.6 | 1.05 | 9.08 | 0.92 | 53.09 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 214.31 | 2 | 1.84666 / 23.9 | element 1 |
| 2 | 85.357 | 8.6 | 1.7725 / 49.6 | element 2 |
| 3 | 334.696 | 0.15 | air |  |
| 4 | 58.434 | 6.96 | 1.804 / 46.6 | element 3 |
| 5 | 104.363 | d5 | air |  |
| 6 | 84.749 | 0.05 | 1.52421 / 51.4 | element 4, asphere |
| 7 | 59.53 | 1.5 | 1.883 / 40.8 | element 5 |
| 8 | 16.668 | 8.28 | air |  |
| 9 | -46.739 | 1.2 | 1.59282 / 68.6 | element 6 |
| 10 | 29.584 | 3.77 | 1.83481 / 42.7 | element 7 |
| 11 | 41.274 | 0.23 | air |  |
| 12 | 36.615 | 4.88 | 1.51742 / 52.4 | element 8 |
| 13 | -54.495 | 3.07 | air |  |
| 14 | -20.885 | 1.2 | 1.51742 / 52.4 | element 9 |
| 15 | 113.075 | 2.54 | 1.84666 / 23.9 | element 10 |
| 16 | -81.636 | d16 | air |  |
| 17 | infinity | 0.25 | air | stop |
| 18 | 31.551 | 3.98 | 1.497 / 81.5 | element 11 |
| 19 | 146.999 | 0.15 | air |  |
| 20 | 34.745 | 1.6 | 1.834 / 37.2 | element 12 |
| 21 | 18.906 | 10.75 | 1.497 / 81.5 | element 13 |
| 22 | -118.586 | 0.15 | air |  |
| 23 | 91.061 | 6.41 | 1.7725 / 49.6 | element 14, asphere |
| 24 | -29.797 | 1.5 | 1.834 / 37.2 | element 15 |
| 25 | -68.933 | d25 | air |  |
| 26 | -89.645 | 3.95 | 1.80809 / 22.8 | element 16 |
| 27 | -24.421 | 1.2 | 1.816 / 46.6 | element 17 |
| 28 | 61.98 | d28 | air | asphere |
| 29 | 51.86 | 6.41 | 1.5924 / 68.3 | element 18 |
| 30 | -42.592 | 0.15 | air |  |
| 31 | 134.5 | 4.86 | 1.497 / 81.5 | element 19 |
| 32 | -41.347 | 1.5 | 1.84666 / 23.9 | element 20 |
| 33 | 58.026 | 2.31 | air |  |
| 34 | 191.875 | 2.31 | 1.85006 / 40.2 | element 21, asphere |
| 35 | -126.942 | d35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.30747E-05 | -7.43299E-09 | -7.41602E-12 | 7.77842E-14 |
| 23 | 0 | -6.87604E-06 | 2.24848E-09 | -1.10262E-11 | 7.00033E-14 |
| 28 | 0 | -1.07649E-06 | 2.92429E-10 | -8.1172E-12 | 3.01831E-14 |
| 34 | 0 | -5.49366E-06 | -2.75698E-09 | -8.44615E-12 | -6.02441E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.42 | mm | 0.154 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.22 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 34.91 | mm | 0.14 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 31.79 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 42.01 | mm | 0.168 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 68.25 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.59 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 53.09 | mm | 0.212 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, back
  focus.
- **Doubtful values** `ih_1` (calculated 20.9275), `ih_3` (calculated 22.1545): the printed height
  is that without distortion.
