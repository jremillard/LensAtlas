# Zoom lens, 13 elements, 4.42 to 148.25 mm, f/2.7 to 5.03

- lens: US8976271B2/example-8
- source: US8976271B2
- example: Numerical Example 8, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.42 to 148.25
- f_number: 2.7 to 5.03
- half_field_deg: 37.01 to 1.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup apparatus".
It has 13 elements and 2 aspheric surfaces. The focal length is 4.42 to 148.25 mm at f/2.7 to 5.03,
with a half field of 37.01 to 1.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d19 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.42 | 2.7 | 37.01 | 0.92 | 31.72 | 12.69 | 2.68 | 3.22 | 8.78 |
| 2 | 12.77 | 4.26 | 16.88 | 17.42 | 17.57 | 0.5 | 3.23 | 5.67 | 15.48 |
| 3 | 148.25 | 5.03 | 1.5 | 62.79 | 1.27 | 3.21 | 2.48 | 24.2 | 9.83 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.067 | 1.8 | 1.8061 / 33.3 | element 1 |
| 2 | 52.885 | 5.03 | 1.497 / 81.5 | element 2 |
| 3 | -218.6 | 0.18 | air |  |
| 4 | 45.553 | 3.22 | 1.59282 / 68.6 | element 3 |
| 5 | 131.49 | d5 | air |  |
| 6 | 120.679 | 0.95 | 1.883 / 40.8 | element 4 |
| 7 | 8.615 | 4.92 | air |  |
| 8 | -34.305 | 0.7 | 1.7725 / 49.6 | element 5 |
| 9 | 28.642 | 0.2 | air |  |
| 10 | 16.947 | 2.3 | 1.92286 / 18.9 | element 6 |
| 11 | 89.165 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 9.778 | 4.3 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -74.715 | 1.67 | air | asphere |
| 15 | 38.527 | 0.5 | 1.64769 / 33.8 | element 8 |
| 16 | 10.092 | 0.37 | air |  |
| 17 | 13.822 | 0.5 | 1.804 / 46.6 | element 9 |
| 18 | 8.013 | 2.11 | 1.48749 / 70.2 | element 10 |
| 19 | -31.006 | d19 | air |  |
| 20 | -564.447 | 0.7 | 1.48749 / 70.2 | element 11 |
| 21 | 26.449 | d21 | air |  |
| 22 | 20.74 | 2.25 | 1.7859 / 44.2 | element 12 |
| 23 | -55.591 | 1.26 | 1.94595 / 18 | element 13 |
| 24 | -1698.441 | d24 | air |  |
| 25 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 26 | infinity | 0.47 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 28 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.529634 | -2.2601E-05 | 1.07748E-07 | -2.96223E-08 | 7.23156E-10 |
| 14 | -241.36 | -2.87477E-05 | 3.05881E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.42 | mm | 0.0177 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.53 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.01 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 12.77 | mm | 0.0511 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.53 | mm | 0.00639 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.88 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 148.25 | mm | 0.593 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.53 | mm | 0.0741 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.5 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 2.90066): the printed height is that without distortion.
