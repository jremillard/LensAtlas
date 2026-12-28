# Wide-angle lens, 14 elements, 12.35 mm, f/2.88

- lens: US11415785B2/embodiment-1
- source: US11415785B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.35
- f_number: 2.88
- half_field_deg: 60.28
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus including the same". It has 14 elements and 4 aspheric surfaces. The focal length is 12.35
mm at f/2.88, with a half field of 60.28 degrees.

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
- Half field: 60.28 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 160.174 | 2.5 | 1.58313 / 59.4 | element 1, asphere |
| 2 | 12.313 | 3.75 | air | asphere |
| 3 | 19.395 | 1.5 | 1.497 / 81.5 | element 2 |
| 4 | 10.121 | 11.53 | air |  |
| 5 | -10.896 | 1.45 | 1.64 / 60.1 | element 3 |
| 6 | -9.218 | 1 | 1.80518 / 25.4 | element 4 |
| 7 | -17.732 | 0.2 | air |  |
| 8 | 167.148 | 4.43 | 1.76182 / 26.5 | element 5 |
| 9 | -9.61 | 1 | 1.92286 / 20.9 | element 6 |
| 10 | -16.471 | 2.45 | air |  |
| 11 | infinity | 2.61 | air | stop |
| 12 | 20.673 | 3.35 | 1.71736 / 29.5 | element 7 |
| 13 | -23.924 | 1.2 | 1.834 / 37.2 | element 8 |
| 14 | 10.052 | 6.57 | 1.56384 / 60.7 | element 9 |
| 15 | -44.138 | 0.15 | air |  |
| 16 | 57.338 | 2.02 | 1.6935 / 50.8 | element 10 |
| 17 | -811.759 | 0.15 | air |  |
| 18 | 30.251 | 7.15 | 1.43875 / 94.7 | element 11 |
| 19 | -14.611 | 0.2 | air |  |
| 20 | -26.208 | 1 | 1.91082 / 35.3 | element 12 |
| 21 | 20.621 | 7.62 | 1.497 / 81.5 | element 13 |
| 22 | -14.416 | 0.15 | air |  |
| 23 | -29.485 | 1.7 | 1.80625 / 40.9 | element 14, asphere |
| 24 | -144.804 | 16.54 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -17.0102 | 6.59643E-05 | -2.74745E-07 | 6.80017E-10 | -9.63328E-13 | 5.97567E-16 |
| 2 | -0.402034 | 2.55727E-05 | 4.21826E-07 | -3.74213E-09 | -1.42096E-11 | 5.42009E-14 |
| 23 | -0.0164175 | -1.35194E-04 | -5.37724E-07 | 1.29614E-08 | -1.99767E-10 | 9.07686E-13 |
| 24 | -2916.25 | -1.02443E-04 | 1.47875E-06 | -1.22809E-08 | 5.7751E-11 | -8.83148E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.35 | mm | 0.0494 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 60.28 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
