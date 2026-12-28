# Zoom lens, 14 elements, 15.45 to 29.15 mm, f/4.6 to 6.32

- lens: US12572001B2/embodiment-1
- source: US12572001B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.45 to 29.15
- f_number: 4.6 to 6.32
- half_field_deg: 49.36 to 36.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image capture apparatus having
the same". It has 14 elements and 2 aspheric surfaces. The focal length is 15.45 to 29.15 mm at
f/4.6 to 6.32, with a half field of 49.36 to 36.19 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d19 | d22 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 15.45 | 4.6 | 49.36 | 25.18 | 2.67 | 7.82 | 1.2 |
| 2 | 20.34 | 5.25 | 44.61 | 13.47 | 3.3 | 7.19 | 7.49 |
| 3 | 29.15 | 6.32 | 36.19 | 1.21 | 5.13 | 5.36 | 16.92 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.932 | 1.8 | 2.001 / 29.1 | element 1 |
| 2 | 19.277 | 7.27 | air |  |
| 3 | 81.393 | 1.4 | 1.84943 / 42.6 | element 2 |
| 4 | 20.862 | 6.78 | air |  |
| 5 | -32.534 | 1.3 | 1.497 / 81.5 | element 3 |
| 6 | 39.245 | 0.34 | air |  |
| 7 | 36.818 | 6.92 | 1.78582 / 36.7 | element 4 |
| 8 | -45.455 | d8 | air |  |
| 9 | 46.667 | 1.8 | 1.60738 / 56.8 | element 5 |
| 10 | infinity | 3 | air |  |
| 11 | infinity | 3 | air | stop |
| 12 | 88.981 | 1 | 1.804 / 46.5 | element 6 |
| 13 | 19.604 | 2.53 | 1.713 / 53.9 | element 7 |
| 14 | -123.595 | 2 | air |  |
| 15 | 16.661 | 2.78 | 1.51633 / 64.1 | element 8 |
| 16 | 47.619 | 4.87 | air |  |
| 17 | 34.51 | 1 | 1.90043 / 37.4 | element 9 |
| 18 | 11.58 | 5.34 | 1.497 / 81.5 | element 10 |
| 19 | -36.852 | d19 | air |  |
| 20 | -26.584 | 3.17 | 1.7725 / 49.6 | element 11 |
| 21 | -13 | 1.1 | 1.85107 / 36.9 | element 12 |
| 22 | -225.385 | d22 | air |  |
| 23 | -50 | 3 | 1.5311 / 55.9 | element 13, asphere |
| 24 | -34.796 | d24 | air | asphere |
| 25 | -157.498 | 4.5 | 1.79008 / 48.6 | element 14 |
| 26 | -45 | 13.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | 0 | -7.50939E-05 | 6.59902E-07 | -4.44635E-09 | 1.37303E-11 |
| 24 | 0 | -3.0953E-05 | 4.44991E-07 | -1.75524E-09 | 4.5172E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.45 | mm | 0.0618 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.5 | mm | 0.054 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 49.36 deg, position 1 | 18 | mm | 0.36 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 20.34 | mm | 0.0814 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.5 | mm | 0.054 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 44.61 deg, position 2 | 20.06 | mm | 0.401 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 29.15 | mm | 0.117 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 13.5 | mm | 0.054 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 36.19 deg, position 3 | 21.33 | mm | 0.427 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 15.4632), `ih_2` (calculated 18.6991): the printed height
  is that without distortion.
