# Zoom lens, 13 elements, 5.15 to 72.05 mm, f/3.31 to 6.07

- lens: US8928989B2/example-6
- source: US8928989B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 72.05
- f_number: 3.31 to 6.07
- half_field_deg: 33.51 to 3.08
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 13 elements and 4 aspheric surfaces. The focal length is 5.15 to 72.05 mm at
f/3.31 to 6.07, with a half field of 33.51 to 3.08 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d23 | d25 | d27 | d31 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 3.31 | 33.51 | 0.68 | 7.04 | 13.16 | 1.26 | 7.34 | 7.92 | 0.49493 |
| 2 | 16.68 | 4.55 | 13.08 | 7.7 | 2.34 | 4.6 | 9.82 | 7.2 | 8.06 | 0.477074 |
| 3 | 72.05 | 6.07 | 3.08 | 16.59 | 0.83 | 0.3 | 14.12 | 12.37 | 2.89 | 0.442388 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.995 | 1.1 | 1.84666 / 23.8 | element 1 |
| 2 | 19.237 | 4 | 1.59282 / 68.6 | element 2 |
| 3 | 129.013 | 0.1 | air |  |
| 4 | 21.484 | 2 | 1.7725 / 49.6 | element 3 |
| 5 | 77.246 | d5 | air |  |
| 6 | 2770.857 | 1.05 | 1.85135 / 40.1 | element 4 |
| 7 | 6.075 | 3.88 | air | asphere |
| 8 | -14.789 | 0.6 | 1.883 / 40.8 | element 5 |
| 9 | 35.129 | 0.1 | air |  |
| 10 | 19.661 | 2.5 | 1.94595 / 18 | element 6 |
| 11 | -27.291 | d11 | air |  |
| 12 | infinity | 8 | 1.834 / 37.2 |  |
| 13 | infinity | 0.81 | air |  |
| 14 | -16.935 | 0.6 | 1.883 / 40.8 | element 7 |
| 15 | -34.443 | d15 | air |  |
| 16 | 8.939 | 2.6 | 1.55332 / 71.7 | element 8, asphere |
| 17 | -37.742 | 1 | air | asphere |
| 18 | infinity | 1 | air | stop |
| 19 | 11.439 | 0.6 | 1.8061 / 33.3 | element 9 |
| 20 | 7.214 | 1.18 | air |  |
| 21 | 13.305 | 2.8 | 1.497 / 81.5 | element 10 |
| 22 | -7.865 | 0.6 | 1.883 / 40.8 | element 11 |
| 23 | -15.269 | d23 | air |  |
| 24 | -37.463 | 0.7 | 1.48749 / 70.2 | element 12 |
| 25 | 13.868 | d25 | air |  |
| 26 | 13.687 | 3.15 | 1.48749 / 70.2 | element 13, asphere |
| 27 | -25.41 | d27 | air |  |
| 28 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 29 | infinity | 1.5 | air |  |
| 30 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.384786 | 6.27857E-05 | 4.96701E-07 | 9.99933E-08 | -9.53117E-10 |
| 16 | -0.690777 | -2.90468E-05 | -2.03489E-07 | -3.95408E-09 | 0 |
| 17 | -33.242 | -5.36955E-05 | 0 | 0 | 0 |
| 26 | 0 | -2.18835E-05 | -5.64572E-08 | -1.39247E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.51 deg, position 1 | 3.41 | mm | 0.0682 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 16.68 | mm | 0.0667 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.08 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 72.05 | mm | 0.288 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.08 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.075): the printed height is that without distortion.
- **Doubtful value** `bf_3` (calculated 0.442388): printed BF 0.50 is nominal; the paraxial focus of
  the rounded tele data is 0.442.
