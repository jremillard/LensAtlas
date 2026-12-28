# Zoom lens, 19 elements, 72.48 to 200.68 mm, f/4.58 to 5.39

- lens: US8665531B2/example-1
- source: US8665531B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 72.48 to 200.68
- f_number: 4.58 to 5.39
- half_field_deg: 16.62 to 6.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 19 elements and one
aspheric surface. The focal length is 72.48 to 200.68 mm at f/4.58 to 5.39, with a half field of
16.62 to 6.15 degrees. The table gives 5 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d12 | d16 | d19 | d26 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 72.48 | 4.58 | 16.62 | 2.29 | 9.16 | 3.26 | 8.66 | 13.79 | 2.21 |
| 2 | 135.49 | 4.94 | 9.07 | 34.35 | 4.96 | 10.76 | 5.35 | 11.84 | 4.16 |
| 3 | 290.86 | 5.85 | 4.25 | 60.74 | 0.99 | 17.35 | 2.73 | 0.99 | 15.01 |
| 4 | 100.37 | 4.63 | 12.16 | 20.58 | 6.83 | 7.28 | 6.96 | 13.25 | 2.75 |
| 5 | 200.68 | 5.39 | 6.15 | 49.62 | 3.3 | 14.26 | 3.52 | 7.64 | 8.36 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.85 | air |  |
| 2 | 93.685 | 3.77 | 1.51823 / 59 | element 1 |
| 3 | 296.982 | 0.15 | air |  |
| 4 | 67.271 | 2.2 | 1.84666 / 23.8 | element 2 |
| 5 | 43.225 | 0.8 | 1.76498 / 15 | element 3 |
| 6 | 46.301 | 10 | 1.48749 / 70.2 | element 4 |
| 7 | 2399.304 | d7 | air |  |
| 8 | 1715.304 | 1.1 | 1.85026 / 32.3 | element 5 |
| 9 | 46.248 | 2.02 | air |  |
| 10 | -51.935 | 0.9 | 1.804 / 46.6 | element 6 |
| 11 | 28.909 | 3.19 | 1.84666 / 23.9 | element 7 |
| 12 | -758.867 | d12 | air |  |
| 13 | 29.395 | 1.3 | 1.80518 / 25.4 | element 8 |
| 14 | 19.377 | 5.87 | 1.58313 / 59.4 | element 9 |
| 15 | -69.703 | 1 | air | asphere |
| 16 | infinity | d16 | air | stop |
| 17 | -21.862 | 1.9 | 1.58913 / 61.1 | element 10 |
| 18 | 29.917 | 2.56 | 1.80518 / 25.4 | element 11 |
| 19 | 118.022 | d19 | air |  |
| 20 | -463.65 | 3.83 | 1.58313 / 59.4 | element 12 |
| 21 | -25.424 | 0.15 | air |  |
| 22 | 79.108 | 5.16 | 1.48749 / 70.2 | element 13 |
| 23 | -22.615 | 1 | 1.84666 / 23.9 | element 14 |
| 24 | -59.639 | 0.15 | air |  |
| 25 | 40.122 | 3.64 | 1.56384 / 60.7 | element 15 |
| 26 | -260.994 | d26 | air |  |
| 27 | -152.152 | 1.1 | 1.83481 / 42.7 | element 16 |
| 28 | 32.43 | 1.43 | air |  |
| 29 | 89.79 | 4.38 | 1.80518 / 25.4 | element 17 |
| 30 | -26.311 | 1.1 | 1.83481 / 42.7 | element 18 |
| 31 | 50.788 | d31 | air |  |
| 32 | 40.319 | 3.53 | 1.51742 / 52.4 | element 19 |
| 33 | 98.386 | 39.98 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0 | 1.93579E-06 | -4.61734E-09 | -6.71788E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.48 | mm | 0.29 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.98 | mm | 0.16 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.62 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 135.49 | mm | 0.542 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.98 | mm | 0.16 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.07 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 290.86 | mm | 1.16 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.98 | mm | 0.16 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.25 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 100.37 | mm | 0.401 | printed | TABLE-US-00001 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 39.98 | mm | 0.16 | printed | TABLE-US-00001 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 12.16 deg, position 4 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_5 | focal length | position 5 | 200.68 | mm | 0.803 | printed | TABLE-US-00001 or the text next to it |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 39.98 | mm | 0.16 | printed | TABLE-US-00001 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 6.15 deg, position 5 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_2` (calculated 22.2841), `ih_3` (calculated 22.209), `ih_5` (calculated
  22.2961): the printed height is that without distortion.
