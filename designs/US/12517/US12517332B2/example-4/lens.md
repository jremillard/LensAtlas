# Wide-angle lens, 15 elements, -2.86 mm, f/2.91

- lens: US12517332B2/example-4
- source: US12517332B2
- example: Numerical Example 4, TABLE-US-00022 in text.md
- type: wide-angle lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -2.86
- f_number: 2.91
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Lens apparatus and image pickup
apparatus having the same". It has 15 elements and one aspheric surface. The focal length is -2.86
mm at f/2.91, with a half field of 100 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.242 | 0.76 | 1.90043 / 37.4 | element 1 |
| 2 | 4.008 | 2.05 | air |  |
| 3 | 5.555 | 0.44 | 1.854 / 40.4 | element 2, asphere |
| 4 | 3.009 | 2 | air |  |
| 5 | infinity | 5.5 | 1.883 / 40.8 |  |
| 6 | infinity | 0.43 | air |  |
| 7 | infinity | 0.32 | air | stop |
| 8 | -30.167 | 0.63 | 1.85478 / 24.8 | element 3 |
| 9 | 7.401 | 3.03 | 1.59522 / 67.7 | element 4 |
| 10 | -5.087 | 2.12 | air |  |
| 11 | 12.999 | 3.53 | 1.59522 / 67.7 | element 5 |
| 12 | -10.648 | 0.13 | air |  |
| 13 | 6.09 | 3.49 | 1.59522 / 67.7 | element 6 |
| 14 | -108.693 | 0.53 | air |  |
| 15 | -14.041 | 0.76 | 1.85478 / 24.8 | element 7 |
| 16 | 4.357 | 2.12 | air |  |
| 17 | 15.662 | 3.41 | 2.001 / 29.1 | element 8 |
| 18 | -9.852 | 11.45 | air |  |
| 19 | infinity | 0.51 | 1.738 / 32.3 | element 9 |
| 20 | 13.54 | 2.59 | air |  |
| 21 | 226.286 | 2.48 | 2.00069 / 25.5 | element 10 |
| 22 | -18.842 | 0.22 | air |  |
| 23 | 11.937 | 3.04 | 1.43875 / 94.7 | element 11 |
| 24 | -39.539 | 8.91 | air |  |
| 25 | 30.955 | 0.63 | 1.90366 / 31.3 | element 12 |
| 26 | 6.481 | 4.68 | 1.43875 / 94.7 | element 13 |
| 27 | -18.151 | 2.37 | air |  |
| 28 | 9.458 | 6.55 | 1.48749 / 70.2 | element 14 |
| 29 | -18.776 | 0.2 | air |  |
| 30 | 7.45 | 1.17 | 1.48749 / 70.2 | element 15 |
| 31 | 4.461 | 13.65 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 4.97833E-04 | -1.19457E-04 | 1.99968E-05 | -1.14524E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -2.86 | mm | 0.0114 | printed | TABLE-US-00022 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.65 | mm | 0.0546 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Image height 5 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf` (calculated 13.595): table gives 13.595 vs printed BF 13.65; rows of the
  file match the patent table.
