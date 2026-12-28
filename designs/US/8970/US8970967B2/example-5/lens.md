# Zoom lens, 18 elements, 27.8 to 37.52 mm, f/3.09

- lens: US8970967B2/example-5
- source: US8970967B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 27.8 to 37.52
- f_number: 3.09
- half_field_deg: 36.03 to 28.32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens, image-pickup apparatus having the
same, and image projection apparatus having the same". It has 18 elements and 2 aspheric surfaces.
The focal length is 27.8 to 37.52 mm at f/3.09, with a half field of 36.03 to 28.32 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d11 | d13 | d21 |
|---|---|---|---|---|---|---|
| 1 | 27.8 | 3.09 | 36.03 | 6.2 | 40.9 | 1 |
| 2 | 32.37 | 3.09 | 32 | 4.78 | 24.91 | 18.41 |
| 3 | 37.52 | 3.09 | 28.32 | 6.47 | 5.8 | 35.83 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.284 | 2.2 | 1.83481 / 42.7 | element 1 |
| 2 | 36.183 | 0.1 | 1.67271 / 16.7 | element 2 |
| 3 | 31.927 | 9.96 | air |  |
| 4 | 74.154 | 3.5 | 1.53 / 55.8 | element 3, asphere |
| 5 | 40 | 16.74 | air |  |
| 6 | -61.892 | 5 | 1.56907 / 71.3 | element 4 |
| 7 | 86.644 | 8.27 | air |  |
| 8 | 76.994 | 9.11 | 1.72 / 50.2 | element 5 |
| 9 | -108.106 | 1 | air |  |
| 10 | 47.788 | 3 | 1.6935 / 53.2 | element 6 |
| 11 | 36.647 | d11 | air |  |
| 12 | 77.694 | 4.94 | 1.713 / 53.9 | element 7 |
| 13 | 122.709 | d13 | air |  |
| 14 | 1375.861 | 5 | 1.84666 / 23.8 | element 8 |
| 15 | -210.204 | 5.1 | air |  |
| 16 | -56.361 | 5 | 1.738 / 32.3 | element 9 |
| 17 | 85.513 | 0.15 | air |  |
| 18 | 77.048 | 5.18 | 1.6779 / 55.3 | element 10 |
| 19 | -144.069 | 1.13 | air |  |
| 20 | 711.698 | 5 | 1.6779 / 54.9 | element 11 |
| 21 | -65.049 | d21 | air | asphere |
| 22 | infinity | 11.37 | air | stop |
| 23 | 44.257 | 6.52 | 1.76182 / 26.5 | element 12 |
| 24 | -40.514 | 0.3 | air |  |
| 25 | -38.38 | 3.84 | 1.834 / 37.2 | element 13 |
| 26 | 30.139 | 22.9 | air |  |
| 27 | -326.658 | 11.26 | 1.497 / 81.5 | element 14 |
| 28 | -29.62 | 1.64 | air |  |
| 29 | -35.248 | 2.81 | 1.8 / 29.8 | element 15 |
| 30 | -70.402 | 0.44 | air |  |
| 31 | 399.935 | 9.24 | 1.497 / 81.5 | element 16 |
| 32 | -54.906 | 0.15 | air |  |
| 33 | 77.789 | 2.2 | 1.8 / 29.8 | element 17 |
| 34 | 39.914 | 9.85 | 1.56907 / 71.3 | element 18 |
| 35 | 569.583 | 6.2 | air |  |
| 36 | infinity | 50 | 1.51633 / 64.1 |  |
| 37 | infinity | 0 | air |  |
| 38 | infinity | 36 | 1.6968 / 55.5 |  |
| 39 | infinity | 1.73 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 2.10686 | 1.84233E-06 | 1.0518E-09 | -8.72578E-13 | 1.46748E-15 |
| 21 | -0.516483 | 1.07258E-07 | -2.77166E-10 | 1.00316E-12 | -1.13015E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 27.8 | mm | 0.111 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.73 | mm | 0.0139 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.03 deg, position 1 | 20.23 | mm | 0.405 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 32.37 | mm | 0.129 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.73 | mm | 0.0162 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 32.0 deg, position 2 | 20.23 | mm | 0.405 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 37.52 | mm | 0.15 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.73 | mm | 0.0188 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 28.32 deg, position 3 | 20.23 | mm | 0.405 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
