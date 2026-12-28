# Zoom lens, 12 elements, 4.53 to 90.1 mm, f/3.1 to 7.46

- lens: US9116335B2/example-6
- source: US9116335B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.53 to 90.1
- f_number: 3.1 to 7.46
- half_field_deg: 36.36 to 2.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 6 aspheric surfaces. The focal length is 4.53 to 90.1 mm
at f/3.1 to 7.46, with a half field of 36.36 to 2.46 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.53 | 3.1 | 36.36 | 0.58 | 16.89 | 1.61 | 2.14 | 6.33 |
| 2 | 17.67 | 4.96 | 12.37 | 12.23 | 5.54 | 6.07 | 6.31 | 9.76 |
| 3 | 90.1 | 7.46 | 2.46 | 24.21 | 0.1 | 10.86 | 15.43 | 3.56 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.064 | 0.78 | 1.84666 / 23.9 | element 1 |
| 2 | 23.171 | 3.2 | 1.497 / 81.5 | element 2 |
| 3 | -185.48 | 0.13 | air |  |
| 4 | 32.338 | 2.02 | 1.713 / 53.9 | element 3 |
| 5 | 93.649 | d5 | air |  |
| 6 | -143.439 | 0.42 | 1.804 / 46.6 | element 4 |
| 7 | 5.512 | 2.88 | air |  |
| 8 | -24.674 | 0.4 | 1.72916 / 54.7 | element 5 |
| 9 | 10.754 | 0.1 | air |  |
| 10 | 9.284 | 2.05 | 1.6355 / 23.9 | element 6, asphere |
| 11 | -41.336 | d11 | air | asphere |
| 12 | 6.274 | 1.47 | 1.61405 / 55 | element 7, asphere |
| 13 | 38.359 | 0.73 | air | asphere |
| 14 | infinity | 0.72 | air | stop |
| 15 | 6.383 | 0.5 | 1.6355 / 23.9 | element 8 |
| 16 | 3.896 | 0.73 | air |  |
| 17 | 7.827 | 1.22 | 1.497 / 81.5 | element 9, asphere |
| 18 | -95.885 | 0.2 | air | asphere |
| 19 | infinity | d19 | air |  |
| 20 | 113.86 | 0.4 | 1.883 / 40.8 | element 10 |
| 21 | 18.066 | d21 | air |  |
| 22 | 14.478 | 2.54 | 1.7725 / 49.6 | element 11 |
| 23 | -39.691 | 0.5 | 1.92286 / 18.9 | element 12 |
| 24 | -165.955 | d24 | air |  |
| 25 | infinity | 1 | 1.51633 / 64.1 |  |
| 26 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0.435075 | -2.37954E-04 | -5.85961E-06 | -1.90896E-07 | 1.43676E-08 |
| 11 | -31.4496 | -3.74365E-04 | -9.84448E-06 | 2.76983E-07 | -1.49358E-09 |
| 12 | -1.017 | -4.14614E-04 | -1.54346E-05 | -1.09721E-06 | 1.05705E-07 |
| 13 | -28.4295 | -6.91609E-04 | -2.55995E-05 | 1.8576E-06 | 4.19133E-08 |
| 17 | 0.136129 | 1.73512E-03 | -2.95783E-05 | 2.30519E-05 | 4.91735E-07 |
| 18 | -3026.08 | 1.05336E-03 | 1.98544E-05 | 1.00614E-05 | 7.68646E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.53 | mm | 0.0181 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.36 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 17.67 | mm | 0.0707 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.37 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 90.1 | mm | 0.36 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.46 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, back
  focus.
- **Doubtful values** `ih_1` (calculated 2.94972), `ih_3` (calculated 3.96611): the printed height
  is that without distortion.
