# Zoom lens, 13 elements, 18.5 to 53.35 mm, f/3.6 to 5.88

- lens: US8908284B2/embodiment-2
- source: US8908284B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.35
- f_number: 3.6 to 5.88
- half_field_deg: 36.44 to 14.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus equipped with
zoom lens". It has 13 elements and 3 aspheric surfaces. The focal length is 18.5 to 53.35 mm at
f/3.6 to 5.88, with a half field of 36.44 to 14.36 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d13 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.6 | 36.44 | 0.64 | 9.68 | 3.31 | 3.82 | 12.62 | 0.501638 |
| 2 | 33.53 | 4.72 | 22.16 | 12.33 | 3.51 | 4.9 | 2.24 | 22.7 | 0.476444 |
| 3 | 53.35 | 5.88 | 14.36 | 22.65 | 0.62 | 6.07 | 1.06 | 32.77 | 0.535763 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.562 | 1.7 | 1.84666 / 23.9 | element 1 |
| 2 | 33.313 | 4.76 | 1.713 / 53.9 | element 2 |
| 3 | 247.631 | d3 | air |  |
| 4 | 44.999 | 1.2 | 1.883 / 40.8 | element 3 |
| 5 | 11.109 | 5.16 | air |  |
| 6 | -38.138 | 1 | 1.83481 / 42.7 | element 4 |
| 7 | 49.133 | 0.1 | air |  |
| 8 | 23.786 | 2.19 | 1.94595 / 18 | element 5 |
| 9 | 182.183 | d9 | air |  |
| 10 | 19.827 | 1.35 | 1.7725 / 49.6 | element 6 |
| 11 | 64.764 | d11 | air |  |
| 12 | -15.116 | 0.55 | 1.834 / 37.2 | element 7 |
| 13 | -39.003 | d13 | air |  |
| 14 | 13.334 | 4.28 | 1.6968 / 55.5 | element 8 |
| 15 | -14.349 | 0.6 | 1.84666 / 23.9 | element 9 |
| 16 | -27.315 | 0.8 | air |  |
| 17 | infinity | 2 | air | stop |
| 18 | 42.954 | 1.38 | 1.58313 / 59.4 | element 10, asphere |
| 19 | 169.626 | 3.6 | air | asphere |
| 20 | -55.761 | 0.6 | 1.90366 / 31.3 | element 11 |
| 21 | 25.575 | 5.11 | air |  |
| 22 | 41.137 | 2 | 1.52996 / 55.8 | element 12 |
| 23 | 53.391 | 0.94 | air | asphere |
| 24 | -481.473 | 1.39 | 1.84666 / 23.9 | element 13 |
| 25 | -51.207 | d25 | air |  |
| 26 | infinity | 1.21 | 1.51633 / 64.1 |  |
| 27 | infinity | 1.1 | air |  |
| 28 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 18 | 11.7889 | -1.33689E-04 | -2.50949E-06 | -6.04062E-08 | -1.74258E-09 | 7.19571E-11 |
| 19 | 0 | 1.99647E-04 | -2.33047E-06 | 7.26332E-08 | -4.80612E-09 | 9.66776E-11 |
| 23 | -13.0942 | -2.56689E-05 | -6.31439E-09 | 5.41738E-10 | -3.94493E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.44 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 33.53 | mm | 0.134 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.16 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 53.35 | mm | 0.213 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.36 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 12.5839): the printed height is that without distortion.
