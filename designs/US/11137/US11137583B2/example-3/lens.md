# Zoom lens, 7 elements, 18.6 to 53.35 mm, f/3.63 to 5.88

- lens: US11137583B2/example-3
- source: US11137583B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.6 to 53.35
- f_number: 3.63 to 5.88
- half_field_deg: 36.29 to 14.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image capturing apparatus". It
has 7 elements and 4 aspheric surfaces. The focal length is 18.6 to 53.35 mm at f/3.63 to 5.88, with
a half field of 36.29 to 14.36 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d16 |
|---|---|---|---|---|---|---|
| 1 | 18.6 | 3.63 | 36.29 | 54.99 | 6.11 | 38.56 |
| 2 | 36 | 5.88 | 20.78 | 15.5 | 3.82 | 56.39 |
| 3 | 53.35 | 5.88 | 14.36 | 2.37 | 2.8 | 73.67 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -224.165 | 1.5 | 1.59349 / 67 | element 1 |
| 2 | 21.217 | 1.01 | air |  |
| 3 | 18.508 | 2.3 | 1.5311 / 55.9 | element 2, asphere |
| 4 | 15.081 | 11.36 | air | asphere |
| 5 | 36.541 | 3.03 | 1.84666 / 23.8 | element 3 |
| 6 | 55.499 | d6 | air |  |
| 7 | infinity | 0.11 | air | stop |
| 8 | 19.754 | 6 | 1.497 / 81.5 | element 4 |
| 9 | -56.443 | 7.33 | air |  |
| 10 | -21.021 | 0.55 | 1.8 / 29.8 | element 5 |
| 11 | -98.7 | d11 | air |  |
| 12 | 27.239 | 3 | 1.5311 / 55.9 | element 6, asphere |
| 13 | 26.032 | 1.77 | air | asphere |
| 14 | -80.035 | 3.1 | 1.48749 / 70.2 | element 7 |
| 15 | -16.557 | 0.1 | air |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -3.48534E-05 | 7.5779E-08 | -8.37993E-10 | 3.58698E-12 | -5.66764E-15 |
| 4 | -0.279824 | -5.36578E-05 | 8.26563E-08 | -1.29623E-09 | 6.02379E-12 | -1.1081E-14 |
| 12 | 0 | -6.61953E-05 | -4.14241E-07 | -7.76525E-09 | 1.95146E-10 | -1.57027E-12 |
| 13 | 0 | -1.85266E-05 | -4.71949E-07 | -6.57076E-09 | 1.76371E-10 | -1.28842E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.6 | mm | 0.0744 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.56 | mm | 0.154 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.29 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 36 | mm | 0.144 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 56.39 | mm | 0.226 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.78 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 53.35 | mm | 0.213 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 73.67 | mm | 0.295 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.36 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 12.2707), `ih_2` (calculated 13.3687): the printed height
  is that without distortion.
