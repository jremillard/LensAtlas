# Zoom lens, 8 elements, 3.31 to 18.83 mm, f/2.88 to 6.08

- lens: US8988782B2/example-7
- source: US8988782B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.31 to 18.83
- f_number: 2.88 to 6.08
- half_field_deg: 44.9 to 11.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 8 elements and 6 aspheric surfaces. The focal length is 3.31 to 18.83 mm
at f/2.88 to 6.08, with a half field of 44.9 to 11.63 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 3.31 | 2.88 | 44.9 | 16.71 | 0.37 | 1.57 | 4.23 |
| 2 | 10.89 | 4.48 | 19.59 | 2.52 | 7.63 | 3.68 | 4.44 |
| 3 | 18.83 | 6.08 | 11.63 | 0.59 | 9.41 | 12.58 | 3.35 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1410.574 | 0.7 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 4.55 | 2.47 | air | asphere |
| 3 | 10.222 | 1.4 | 2.14352 / 17.8 | element 2 |
| 4 | 18.28 | d4 | air |  |
| 5 | infinity | -0.3 | air |  |
| 6 | 6.747 | 1.82 | 1.83441 / 37.3 | element 3, asphere |
| 7 | -742.861 | 0.2 | air | asphere |
| 8 | 7.177 | 0.89 | 1.497 / 81.5 | element 4 |
| 9 | 24.357 | 0.4 | 1.92286 / 20.9 | element 5 |
| 10 | 4.941 | 1.02 | air |  |
| 11 | -27.497 | 1.04 | 1.55332 / 71.7 | element 6 |
| 12 | -5.89 | 0.5 | air | asphere |
| 13 | infinity | d13 | air | stop |
| 14 | 25.48 | 0.7 | 1.48749 / 70.2 | element 7 |
| 15 | 11.353 | d15 | air |  |
| 16 | 19.674 | 1.58 | 1.58313 / 59.4 | element 8 |
| 17 | -24.556 | d17 | air | asphere |
| 18 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 27044.9 | -1.29136E-04 | 3.58661E-06 | -5.50118E-08 | 2.35504E-10 |
| 2 | -1.73888 | 9.66331E-04 | -1.23088E-05 | 3.04529E-07 | -6.98689E-09 |
| 6 | -0.307844 | -2.47442E-04 | -1.5666E-05 | 2.11722E-06 | -2.44666E-07 |
| 7 | 23826 | 4.60256E-04 | -8.77407E-06 | 1.21923E-06 | -2.78154E-07 |
| 12 | 0.153751 | -1.0595E-04 | -3.53891E-05 | 1.9372E-06 | -1.32949E-07 |
| 17 | 12.4583 | 3.85588E-04 | -1.35466E-05 | 6.68126E-07 | -9.48034E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.31 | mm | 0.0132 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.05 | mm | 0.0202 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.9 deg, position 1 | 3.3 | mm | 0.066 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 10.89 | mm | 0.0436 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.27 | mm | 0.0211 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.59 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 18.83 | mm | 0.0753 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.18 | mm | 0.0167 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.63 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 2.81621), `ih_3` (calculated 3.9949): the printed height is
  that without distortion.
- **Doubtful value** `bf_2` (calculated 5.22697): printed BF is the tabulated spacing to the image;
  the paraxial focus of the printed data (group focal lengths agree) lies 0.04 mm short of it.
- **Doubtful value** `bf_3` (calculated 4.10626): printed BF is the tabulated spacing to the image;
  the paraxial focus of the printed data (group focal lengths agree) lies 0.07 mm short of it.
