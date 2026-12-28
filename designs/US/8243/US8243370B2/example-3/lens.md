# Zoom lens, 7 elements, 6.11 to 23.4 mm, f/2.06 to 5.35

- lens: US8243370B2/example-3
- source: US8243370B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.11 to 23.4
- f_number: 2.06 to 5.35
- half_field_deg: 33.67 to 11.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus". It has
7 elements and 4 aspheric surfaces. The focal length is 6.11 to 23.4 mm at f/2.06 to 5.35, with a
half field of 33.67 to 11.18 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 6.11 | 2.06 | 33.67 | 18.41 | 4.7 | 3.28 |
| 2 | 14.71 | 3.71 | 17.45 | 5.03 | 14.68 | 3.16 |
| 3 | 23.4 | 5.35 | 11.18 | 1.5 | 24.65 | 3.05 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10840.973 | 1.3 | 1.84954 / 40.1 | element 1, asphere |
| 2 | 6.73 | 2.55 | air | asphere |
| 3 | 12.556 | 2.05 | 1.92286 / 18.9 | element 2 |
| 4 | 28.855 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | infinity | 0.2 | air |  |
| 7 | 7.319 | 2.7 | 1.76414 / 49 | element 3, asphere |
| 8 | 377.634 | 0.2 | air | asphere |
| 9 | 8.272 | 1.6 | 1.883 / 40.8 | element 4 |
| 10 | -168.841 | 0.4 | 2.00069 / 25.5 | element 5 |
| 11 | 4.735 | 2.31 | air |  |
| 12 | 21.643 | 1.6 | 1.883 / 40.8 | element 6 |
| 13 | -1384.644 | 0.6 | air |  |
| 14 | infinity | d14 | air |  |
| 15 | 20.294 | 1.8 | 1.60311 / 60.6 | element 7 |
| 16 | -83.433 | d16 | air |  |
| 17 | infinity | 1 | 1.51633 / 64.1 |  |
| 18 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -754512000 | -3.5438E-05 | 9.12293E-07 | -3.38114E-09 | -3.29861E-11 |
| 2 | -2.43576 | 6.7638E-04 | -8.69639E-06 | 1.94875E-07 | -1.9648E-09 |
| 7 | -0.289275 | -1.05883E-04 | -1.41065E-06 | 0 | 0 |
| 8 | 2140.84 | 1.23606E-05 | -7.3791E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.11 | mm | 0.0244 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.6 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.67 deg, position 1 | 4.07 | mm | 0.0814 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 14.71 | mm | 0.0588 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.6 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.45 deg, position 2 | 4.63 | mm | 0.0926 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 23.4 | mm | 0.0936 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.6 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.18 deg, position 3 | 4.63 | mm | 0.0926 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.69499): the printed height is that without distortion.
