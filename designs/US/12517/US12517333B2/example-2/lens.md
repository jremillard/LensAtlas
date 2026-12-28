# Zoom lens, 8 elements, 24.72 to 48.52 mm, f/4.64 to 6.49

- lens: US12517333B2/example-2
- source: US12517333B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 48.52
- f_number: 4.64 to 6.49
- half_field_deg: 36.09 to 23.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 8 elements and 3 aspheric surfaces. The focal length is 24.72 to 48.52 mm at
f/4.64 to 6.49, with a half field of 36.09 to 23.01 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4.64 | 36.09 | 30.74 | 7.26 | 11.25 | 16.96 |
| 2 | 36.55 | 5.88 | 28.56 | 11.26 | 7.81 | 10.7 | 26.55 |
| 3 | 48.52 | 6.49 | 23.01 | 1.09 | 8.06 | 10.44 | 36.14 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 194.836 | 1.4 | 1.63854 / 55.4 | element 1 |
| 2 | 19.216 | 7.45 | air |  |
| 3 | 97.731 | 3.3 | 1.5311 / 55.9 | element 2, asphere |
| 4 | 50.481 | 0.15 | air |  |
| 5 | 25.378 | 3.36 | 1.74077 / 27.8 | element 3 |
| 6 | 40.484 | d6 | air |  |
| 7 | 28.994 | 1.78 | 1.95375 / 32.3 | element 4 |
| 8 | -2837.037 | 4.32 | air |  |
| 9 | -36.87 | 0.55 | 1.8081 / 22.8 | element 5 |
| 10 | 26.363 | 0.35 | air |  |
| 11 | 61.033 | 1.82 | 1.8515 / 40.8 | element 6 |
| 12 | -30.9 | 2.06 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | infinity | 9.45 | air |  |
| 15 | -87.219 | 2.77 | 1.48749 / 70.2 | element 7 |
| 16 | -22.88 | d16 | air |  |
| 17 | -140.744 | 3.55 | 1.5311 / 55.9 | element 8, asphere |
| 18 | 244.765 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.74257E-06 | -2.46696E-09 | 7.75729E-11 | -3.31377E-13 | 8.09051E-16 |
| 17 | 0 | -8.76708E-05 | 1.10417E-07 | 2.08926E-09 | -3.00779E-11 | 1.05365E-13 |
| 18 | 0 | -8.0541E-05 | 2.07802E-07 | 2.03128E-10 | -8.66422E-12 | 2.90115E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.96 | mm | 0.0678 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.09 deg, position 1 | 18.02 | mm | 0.36 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 36.55 | mm | 0.146 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.55 | mm | 0.106 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 28.56 deg, position 2 | 19.9 | mm | 0.398 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 48.52 | mm | 0.194 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 36.14 | mm | 0.145 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 23.01 deg, position 3 | 20.61 | mm | 0.412 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 15.6799), `ih_2` (calculated 18.6085), `ih_3` (calculated
  19.8399): the printed height is that without distortion.
