# Zoom lens, 17 elements, 9.27 to 17.46 mm, f/4.12

- lens: US12411324B2/example-2
- source: US12411324B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.27 to 17.46
- f_number: 4.12
- half_field_deg: 64.34 to 51.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging apparatus including the
same". It has 17 elements and 5 aspheric surfaces. The focal length is 9.27 to 17.46 mm at f/4.12,
with a half field of 64.34 to 51.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d10 | d11 | d17 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.27 | 4.12 | 64.34 | 19.78 | 1.35 | 2.66 | 1.62 | 3.13 |
| 2 | 12.8 | 4.12 | 58.27 | 9.25 | 1.41 | 2.73 | 1.86 | 10.67 |
| 3 | 17.46 | 4.12 | 51.1 | 2 | 1.4 | 2.71 | 2 | 20.92 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.574 | 3.5 | 1.58313 / 59.4 | element 1, asphere |
| 2 | 13.158 | 8.7 | air | asphere |
| 3 | 62.75 | 2.3 | 1.7725 / 49.6 | element 2 |
| 4 | 21.374 | 6.69 | air |  |
| 5 | 137.929 | 2.3 | 1.854 / 40.4 | element 3, asphere |
| 6 | 27.16 | 6.58 | air | asphere |
| 7 | -33.966 | 1.2 | 1.497 / 81.5 | element 4 |
| 8 | 33.106 | 0.2 | air |  |
| 9 | 27.579 | 6.16 | 1.738 / 32.3 | element 5 |
| 10 | -57.136 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 16.161 | 1 | 1.92286 / 18.9 | element 6 |
| 13 | 10.885 | 4.57 | 1.5784 / 62.8 | element 7 |
| 14 | 165.918 | 1.11 | air |  |
| 15 | -50.285 | 1 | 1.8707 / 40.7 | element 8 |
| 16 | 12.492 | 4.81 | 1.84666 / 23.9 | element 9 |
| 17 | -54.788 | d17 | air |  |
| 18 | 18.101 | 1.2 | 1.91082 / 35.3 | element 10 |
| 19 | 12.663 | 7.47 | 1.497 / 81.5 | element 11 |
| 20 | -18.043 | 0.2 | air |  |
| 21 | -22.014 | 1.1 | 1.90043 / 37.4 | element 12 |
| 22 | -193.865 | 0.2 | air |  |
| 23 | 19.5 | 1.5 | 1.95375 / 32.3 | element 13 |
| 24 | 12.666 | 7.22 | 1.497 / 81.5 | element 14 |
| 25 | -58.816 | d25 | air |  |
| 26 | -77.191 | 1.5 | 1.854 / 40.4 | element 15, asphere |
| 27 | 21.824 | 6.54 | 1.497 / 81.5 | element 16 |
| 28 | -54.068 | d28 | air |  |
| 29 | -248.857 | 3.55 | 1.84666 / 23.8 | element 17 |
| 30 | -63.598 | 15.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -8.50776E-06 | 1.14899E-08 | -8.44163E-12 | 3.70796E-15 | 0 |
| 2 | -1.75103 | 3.67876E-05 | -1.21075E-07 | 2.76245E-11 | 1.64998E-13 | -1.20578E-16 |
| 5 | 0 | 6.19388E-06 | -8.51252E-08 | 1.61905E-10 | 0 | 0 |
| 6 | 2.88261 | 2.27718E-05 | -2.18414E-08 | 2.74384E-11 | 0 | 0 |
| 26 | 0 | -4.20828E-05 | 2.55787E-08 | -4.64042E-10 | 6.61699E-12 | 4.68151E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.27 | mm | 0.0371 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.37 | mm | 0.0615 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 64.34 deg, position 1 | 19.3 | mm | 0.386 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 12.8 | mm | 0.0512 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.37 | mm | 0.0615 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 58.27 deg, position 2 | 20.7 | mm | 0.414 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 17.46 | mm | 0.0698 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 15.37 | mm | 0.0615 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 51.1 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 17.2592), `ih_2` (calculated 19.627): the printed height is
  that without distortion.
