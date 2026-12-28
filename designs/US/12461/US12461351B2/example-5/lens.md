# Zoom lens, 22 elements, 31.2 to 89.85 mm, f/1.51

- lens: US12461351B2/example-5
- source: US12461351B2
- example: Numerical Example 5, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 31.2 to 89.85
- f_number: 1.51
- half_field_deg: 25.38 to 9.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
22 elements and one aspheric surface. The focal length is 31.2 to 89.85 mm at f/1.51, with a half
field of 25.38 to 9.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d14 | d21 | d23 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 31.2 | 1.51 | 25.38 | 0.8 | 29.28 | 9.29 | 26.24 |
| 2 | 49.8 | 1.51 | 16.55 | 28.19 | 8.15 | 11.26 | 18 |
| 3 | 89.85 | 1.51 | 9.35 | 55.59 | 3.94 | 2.12 | 3.95 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 516.54 | 9.64 | 1.54072 / 47.2 | element 1 |
| 2 | -222.109 | 0.2 | air |  |
| 3 | -373.732 | 3 | 1.64 / 60.1 | element 2 |
| 4 | 125.124 | 29.41 | air |  |
| 5 | -132.505 | 2.4 | 1.7725 / 49.6 | element 3 |
| 6 | 263.081 | 3.97 | 1.92286 / 18.9 | element 4 |
| 7 | 1651.195 | 1.37 | air |  |
| 8 | 581.972 | 7.62 | 1.713 / 53.9 | element 5 |
| 9 | -138.468 | 0.3 | air |  |
| 10 | 195.533 | 2.5 | 1.85478 / 24.8 | element 6 |
| 11 | 77.806 | 12.48 | 1.43875 / 94.7 | element 7 |
| 12 | -241.835 | 0.2 | air |  |
| 13 | 75.207 | 9.54 | 1.713 / 53.9 | element 8 |
| 14 | 548.991 | d14 | air |  |
| 15 | 201.621 | 1.5 | 1.43875 / 94.7 | element 9 |
| 16 | 38.116 | 5.5 | air |  |
| 17 | -764.821 | 1.5 | 1.65412 / 39.7 | element 10 |
| 18 | 40.468 | 4.93 | 1.85478 / 24.8 | element 11 |
| 19 | 119.528 | 4.49 | air |  |
| 20 | -62.581 | 1.5 | 1.883 / 40.8 | element 12 |
| 21 | -170.328 | d21 | air |  |
| 22 | -63.927 | 1.5 | 1.497 / 81.5 | element 13 |
| 23 | 291.433 | d23 | air |  |
| 24 | infinity | 1.38 | air | stop |
| 25 | 86.002 | 6.61 | 1.95375 / 32.3 | element 14 |
| 26 | -214.142 | d26 | air | asphere |
| 27 | 68.275 | 1.5 | 1.85478 / 24.8 | element 15 |
| 28 | 29.252 | 11.55 | 1.43875 / 94.7 | element 16 |
| 29 | -1316.992 | 0.2 | air |  |
| 30 | 136.41 | 7.78 | 1.53775 / 74.7 | element 17 |
| 31 | -65.565 | 3.18 | air |  |
| 32 | -41.581 | 1.5 | 1.67983 / 31.6 | element 18 |
| 33 | 50.29 | 15.34 | 1.85721 / 42.6 | element 19 |
| 34 | -53.432 | 0.19 | air |  |
| 35 | 51.61 | 10.9 | 1.89286 / 20.4 | element 20 |
| 36 | -52.319 | 1.3 | 1.85478 / 24.8 | element 21 |
| 37 | 29.154 | 2.61 | air |  |
| 38 | 45.307 | 5.31 | 1.51815 / 78.9 | element 22 |
| 39 | 242.768 | 42.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 26 | 0 | 1.15159E-06 | -1.41454E-10 | 8.77973E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31.2 | mm | 0.125 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 42.4 | mm | 0.17 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 25.38 deg, position 1 | 14.8 | mm | 0.296 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 49.8 | mm | 0.199 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 42.4 | mm | 0.17 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.55 deg, position 2 | 14.8 | mm | 0.296 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 89.85 | mm | 0.359 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 42.4 | mm | 0.17 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.35 deg, position 3 | 14.8 | mm | 0.296 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 14.2685), `ih_3` (calculated 15.2807): the printed height
  is that without distortion.
