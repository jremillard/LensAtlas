# Zoom lens, 13 elements, 4.63 to 43.99 mm, f/3.2 to 6.07

- lens: US8928989B2/example-3
- source: US8928989B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.63 to 43.99
- f_number: 3.2 to 6.07
- half_field_deg: 35.75 to 5.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 13 elements and 4 aspheric surfaces. The focal length is 4.63 to 43.99 mm at
f/3.2 to 6.07, with a half field of 35.75 to 5.03 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d16 | d23 | d25 | d27 | d31 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.63 | 3.2 | 35.75 | 0.76 | 4.68 | 9.29 | 4.53 | 0.99 | 4.17 | 7.77 | 0.497324 |
| 2 | 16.85 | 4.93 | 12.95 | 10.23 | 1.58 | 3.87 | 2.06 | 8.89 | 8.69 | 3.25 | 0.472549 |
| 3 | 43.99 | 6.07 | 5.03 | 16.37 | 1.09 | 0.47 | 0.31 | 14.04 | 9.38 | 2.56 | 0.440436 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.542 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 20.001 | 3.8 | 1.603 / 65.4 | element 2 |
| 3 | 82.748 | 0.1 | air |  |
| 4 | 22.033 | 2.4 | 1.7725 / 49.6 | element 3 |
| 5 | 76.484 | d5 | air |  |
| 6 | 132.635 | 1.15 | 1.85135 / 40.1 | element 4 |
| 7 | 5.824 | 3.4 | air | asphere |
| 8 | -11.841 | 0.65 | 1.883 / 40.8 | element 5 |
| 9 | 26.152 | 0.15 | air |  |
| 10 | 17.002 | 2.25 | 1.92286 / 18.9 | element 6 |
| 11 | -26.285 | d11 | air |  |
| 12 | infinity | 7 | 1.883 / 40.8 |  |
| 13 | infinity | 0.8 | air |  |
| 14 | -26.364 | 0.65 | 1.64 / 60.1 | element 7 |
| 15 | -52.757 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 9.151 | 2.1 | 1.55332 / 71.7 | element 8, asphere |
| 18 | -32.063 | 2.14 | air | asphere |
| 19 | 12.779 | 0.65 | 1.84666 / 23.8 | element 9 |
| 20 | 7.785 | 1.39 | air |  |
| 21 | 14.743 | 2.5 | 1.51633 / 64.1 | element 10 |
| 22 | -7.948 | 0.65 | 1.883 / 40.8 | element 11 |
| 23 | -14.33 | d23 | air |  |
| 24 | -59.86 | 0.75 | 1.60311 / 60.6 | element 12 |
| 25 | 11.721 | d25 | air |  |
| 26 | 12.799 | 3.15 | 1.5067 / 70.5 | element 13, asphere |
| 27 | -18.021 | d27 | air |  |
| 28 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 29 | infinity | 1.5 | air |  |
| 30 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -1.03449E-04 | 3.7925E-06 | -3.86219E-07 | 7.81047E-09 |
| 17 | -0.495493 | -4.59098E-05 | -1.91545E-06 | 2.21486E-08 | 0 |
| 18 | -39.7025 | -6.69292E-05 | 0 | 0 | 0 |
| 26 | 0 | -6.32748E-05 | -3.51836E-07 | 9.47021E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.75 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 16.85 | mm | 0.0674 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.95 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 43.99 | mm | 0.176 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.03 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.92452): the printed height is that without distortion.
- **Doubtful value** `bf_3` (calculated 0.440436): printed BF 0.50 is nominal; the paraxial focus of
  the rounded tele data is 0.440.
