# Zoom lens, 12 elements, 5.13 to 48.6 mm, f/3.6 to 5.74

- lens: US8928989B2/example-7
- source: US8928989B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.13 to 48.6
- f_number: 3.6 to 5.74
- half_field_deg: 33.31 to 4.56
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 12 elements and 4 aspheric surfaces. The focal length is 5.13 to 48.6 mm at
f/3.6 to 5.74, with a half field of 33.31 to 4.56 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d21 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 3.6 | 33.31 | 0.69 | 4.06 | 13.37 | 10.39 | 4.19 | 0.503149 |
| 2 | 14.47 | 4.86 | 14.99 | 6.04 | 1.1 | 3.6 | 16.25 | 8.1 | 0.497962 |
| 3 | 48.6 | 5.74 | 4.56 | 14.57 | 0.06 | -0.15 | 26.49 | 1.61 | 0.501656 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.911 | 1 | 1.84666 / 23.9 | element 1 |
| 2 | 20.801 | 4 | 1.618 / 63.3 | element 2 |
| 3 | 238.63 | 0.1 | air |  |
| 4 | 19.108 | 2.6 | 1.7725 / 49.6 | element 3 |
| 5 | 62.702 | d5 | air |  |
| 6 | 117.905 | 0.8 | 1.85135 / 40.1 | element 4 |
| 7 | 5.896 | 3.6 | air | asphere |
| 8 | -11.312 | 0.6 | 1.883 / 40.8 | element 5 |
| 9 | 34.929 | 0.1 | air |  |
| 10 | 20.923 | 1.8 | 1.94595 / 18 | element 6 |
| 11 | -30.404 | d11 | air |  |
| 12 | infinity | 8 | 1.834 / 37.2 |  |
| 13 | infinity | d13 | air |  |
| 14 | 9.554 | 2.3 | 1.55332 / 71.7 | element 7, asphere |
| 15 | -12766.102 | 1 | air | asphere |
| 16 | infinity | 1 | air | stop |
| 17 | 9.588 | 0.7 | 1.84666 / 23.9 | element 8 |
| 18 | 7.082 | 0.7 | air |  |
| 19 | 19.688 | 2 | 1.55332 / 71.7 | element 9, asphere |
| 20 | -5.16 | 0.6 | 1.7725 / 49.6 | element 10 |
| 21 | -13.876 | d21 | air |  |
| 22 | 12.12 | 2.2 | 1.7725 / 49.6 | element 11 |
| 23 | 30.4 | 0.7 | 1.94595 / 18 | element 12 |
| 24 | 18.947 | d24 | air |  |
| 25 | infinity | 1 | 1.51633 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | -0.0122408 | -7.64686E-05 | 0 | 0 |
| 14 | -1.76907 | 7.06284E-05 | 3.37752E-06 | -2.21321E-07 |
| 15 | 23734900 | -1.08046E-04 | 0 | 0 |
| 19 | 10.985 | 1.34385E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.31 deg, position 1 | 3.37 | mm | 0.0674 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 14.47 | mm | 0.0579 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.99 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 48.6 | mm | 0.194 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.56 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 3.00142), `ih_2` (calculated 3.77582): the printed height
  is that without distortion.
