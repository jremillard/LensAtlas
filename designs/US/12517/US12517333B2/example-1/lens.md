# Zoom lens, 8 elements, 24.71 to 48.53 mm, f/4.63 to 6.48

- lens: US12517333B2/example-1
- source: US12517333B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.71 to 48.53
- f_number: 4.63 to 6.48
- half_field_deg: 36.23 to 23.08
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 8 elements and 3 aspheric surfaces. The focal length is 24.71 to 48.53 mm at
f/4.63 to 6.48, with a half field of 36.23 to 23.08 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 24.71 | 4.63 | 36.23 | 27.85 | 10.04 | 11.24 | 16.94 |
| 2 | 35.01 | 5.66 | 29.55 | 11.87 | 10.38 | 10.91 | 25.84 |
| 3 | 48.53 | 6.48 | 23.08 | 1.02 | 10.3 | 10.98 | 37.19 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 238.756 | 1.4 | 1.63854 / 55.4 | element 1 |
| 2 | 18.479 | 7.21 | air |  |
| 3 | 994.673 | 3.7 | 1.5311 / 55.9 | element 2, asphere |
| 4 | 56.399 | 0.3 | air |  |
| 5 | 28.004 | 3.6 | 1.69895 / 30.1 | element 3 |
| 6 | 65.231 | d6 | air |  |
| 7 | 21.644 | 3 | 1.90366 / 31.3 | element 4 |
| 8 | -709.102 | 2.6 | air |  |
| 9 | -102.707 | 0.7 | 1.84666 / 23.9 | element 5 |
| 10 | 16.164 | 0.37 | air |  |
| 11 | 26.583 | 2.05 | 1.7725 / 49.6 | element 6 |
| 12 | -76.939 | 2 | air |  |
| 13 | infinity | 6.15 | air | stop |
| 14 | infinity | d14 | air |  |
| 15 | -65.961 | 2.95 | 1.48749 / 70.2 | element 7 |
| 16 | -21.205 | d16 | air |  |
| 17 | -90.404 | 3.5 | 1.5311 / 55.9 | element 8, asphere |
| 18 | -1111.779 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 2.06228E-06 | -3.09541E-09 | 7.24904E-11 | -3.07809E-13 | 9.19241E-16 |
| 17 | 0 | -1.01775E-04 | 1.71677E-07 | 1.83977E-10 | -1.16025E-11 | 2.80092E-14 |
| 18 | 0 | -9.00719E-05 | 2.07355E-07 | -1.21619E-10 | -4.95038E-12 | 1.35424E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.71 | mm | 0.0988 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.94 | mm | 0.0678 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.23 deg, position 1 | 18.1 | mm | 0.362 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 35.01 | mm | 0.14 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.84 | mm | 0.103 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 29.55 deg, position 2 | 19.85 | mm | 0.397 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 48.53 | mm | 0.194 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.19 | mm | 0.149 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 23.08 deg, position 3 | 20.68 | mm | 0.414 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 15.7995), `ih_2` (calculated 18.447), `ih_3` (calculated
  19.8569): the printed height is that without distortion.
