# Wide-angle lens, 17 elements, -2.81 mm, f/2.91

- lens: US12517332B2/example-3
- source: US12517332B2
- example: Numerical Example 3, TABLE-US-00016 in text.md
- type: wide-angle lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -2.81
- f_number: 2.91
- half_field_deg: 110
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Lens apparatus and image pickup
apparatus having the same". It has 17 elements and one aspheric surface. The focal length is -2.81
mm at f/2.91, with a half field of 110 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 110 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.242 | 0.76 | 2.00069 / 25.5 | element 1 |
| 2 | 6.44 | 2.98 | air |  |
| 3 | 7.884 | 0.63 | 1.8081 / 22.8 | element 2 |
| 4 | 4.565 | 3.3 | air |  |
| 5 | 18.508 | 0.44 | 1.58313 / 59.4 | element 3, asphere |
| 6 | 3.146 | 1.95 | air |  |
| 7 | infinity | 6.31 | 1.883 / 40.8 |  |
| 8 | infinity | 0.2 | air |  |
| 9 | infinity | 0.32 | air | stop |
| 10 | 16.988 | 0.63 | 1.85478 / 24.8 | element 4 |
| 11 | 8.205 | 3.53 | 1.59522 / 67.7 | element 5 |
| 12 | -7.283 | 0.94 | air |  |
| 13 | 12.557 | 5.08 | 1.59522 / 67.7 | element 6 |
| 14 | -20.083 | 0.13 | air |  |
| 15 | 6.975 | 3.94 | 1.59522 / 67.7 | element 7 |
| 16 | -20.791 | 0.68 | air |  |
| 17 | -8.574 | 0.76 | 1.85478 / 24.8 | element 8 |
| 18 | 5.046 | 1.99 | air |  |
| 19 | 9.918 | 4.95 | 2.001 / 29.1 | element 9 |
| 20 | -11.762 | 0.39 | air |  |
| 21 | -19.009 | 0.51 | 1.738 / 32.3 | element 10 |
| 22 | -147.5 | 11.69 | air |  |
| 23 | 611.726 | 3.39 | 2.00069 / 25.5 | element 11 |
| 24 | -21.235 | 1.49 | air |  |
| 25 | 15.513 | 3.19 | 1.43875 / 94.7 | element 12 |
| 26 | -12.3 | 0.63 | 1.66565 / 35.6 | element 13 |
| 27 | -35.687 | 8.91 | air |  |
| 28 | 117.232 | 0.63 | 1.90366 / 31.3 | element 14 |
| 29 | 8.1 | 3.27 | 1.43875 / 94.7 | element 15 |
| 30 | -11.698 | 0.2 | air |  |
| 31 | 13.599 | 2.61 | 1.48749 / 70.2 | element 16 |
| 32 | -222.09 | 0.2 | air |  |
| 33 | 17.814 | 3.05 | 1.48749 / 70.2 | element 17 |
| 34 | 20.063 | 15.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -2.93721E-03 | -1.02958E-04 | 1.04946E-05 | -1.6085E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -2.81 | mm | 0.0112 | printed | TABLE-US-00016 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 15.15 | mm | 0.0606 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Image height 5.4 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
