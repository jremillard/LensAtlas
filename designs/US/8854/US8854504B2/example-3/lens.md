# Zoom lens, 10 elements, 18.54 to 53.93 mm, f/3.57 to 5.88

- lens: US8854504B2/example-3
- source: US8854504B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.54 to 53.93
- f_number: 3.57 to 5.88
- half_field_deg: 36.38 to 14.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 10 elements and 2 aspheric surfaces. The focal length is 18.54 to 53.93 mm at
f/3.57 to 5.88, with a half field of 36.38 to 14.21 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d9 | d13 | d15 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.54 | 3.57 | 36.38 | 33.08 | 4.24 | 2.96 | 8.28 | 18.5 |
| 2 | 34.69 | 4.66 | 21.49 | 12.54 | 4.4 | 4.17 | 7.08 | 32.68 |
| 3 | 53.93 | 5.88 | 14.21 | 3.75 | 6.33 | 5.68 | 5.57 | 48.62 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.836 | 1.6 | 1.83481 / 42.7 | element 1 |
| 2 | 19.975 | 4.21 | air |  |
| 3 | 76.003 | 1.2 | 1.65844 / 50.9 | element 2 |
| 4 | 19.85 | 1.44 | air |  |
| 5 | 20.861 | 3.02 | 2.00272 / 19.3 | element 3 |
| 6 | 31.417 | d6 | air |  |
| 7 | 45.751 | 2.27 | 1.51633 / 64.1 | element 4 |
| 8 | -54.098 | 0.7 | 1.7552 / 27.5 | element 5 |
| 9 | -58.643 | d9 | air |  |
| 10 | 11.418 | 0.95 | 1.84666 / 23.8 | element 6 |
| 11 | 8.78 | 5.68 | 1.48749 / 70.2 | element 7 |
| 12 | 1490.785 | 1 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -75.28 | 1.8 | 1.73077 / 40.5 | element 8, asphere |
| 15 | 33.791 | d15 | air |  |
| 16 | -8.925 | 1.3 | 1.58313 / 59.4 | element 9 |
| 17 | -12.208 | 0.5 | air | asphere |
| 18 | 42.016 | 3.08 | 1.58144 / 40.8 | element 10 |
| 19 | -57.056 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | -7.43107E-06 | 7.37782E-08 | 7.18334E-09 | 0 |
| 17 | 0 | 4.44035E-05 | 2.78931E-07 | 1.27927E-08 | -3.90848E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.54 | mm | 0.0742 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.38 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 34.69 | mm | 0.139 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 32.68 | mm | 0.131 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.49 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 53.93 | mm | 0.216 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 48.62 | mm | 0.194 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.21 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 12.4478): the printed height is that without distortion.
