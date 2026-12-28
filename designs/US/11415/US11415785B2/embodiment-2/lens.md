# Wide-angle lens, 14 elements, 14.42 mm, f/2.88

- lens: US11415785B2/embodiment-2
- source: US11415785B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.42
- f_number: 2.88
- half_field_deg: 56.32
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus including the same". It has 14 elements and 4 aspheric surfaces. The focal length is 14.42
mm at f/2.88, with a half field of 56.32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.32 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.756 | 2.92 | 1.59201 / 67 | element 1, asphere |
| 2 | 12.372 | 4.57 | air | asphere |
| 3 | 21.515 | 1.18 | 1.437 / 95.1 | element 2 |
| 4 | 11.286 | 12 | air |  |
| 5 | -12.27 | 1.7 | 1.80518 / 25.4 | element 3 |
| 6 | -21.078 | 0.23 | air |  |
| 7 | 141.18 | 4.06 | 1.76182 / 26.5 | element 4 |
| 8 | -10.76 | 1.17 | 1.86966 / 20 | element 5 |
| 9 | -19.73 | 2.3 | air |  |
| 10 | infinity | 3.06 | air | stop |
| 11 | 24.295 | 2.98 | 1.71736 / 29.5 | element 6 |
| 12 | -65.853 | 1.4 | 1.834 / 37.2 | element 7 |
| 13 | 11.575 | 8.03 | 1.56384 / 60.7 | element 8 |
| 14 | -108.349 | 0.18 | air |  |
| 15 | 130.627 | 2.79 | 1.6935 / 50.8 | element 9 |
| 16 | -59.828 | 0.18 | air |  |
| 17 | 39.992 | 8.19 | 1.43875 / 94.7 | element 10 |
| 18 | -16.891 | 0.23 | air |  |
| 19 | -27.964 | 1.15 | 1.91082 / 35.3 | element 11 |
| 20 | 39.183 | 6.83 | 1.497 / 81.5 | element 12 |
| 21 | -18.801 | 0.18 | air |  |
| 22 | -34.154 | 2 | 1.80625 / 40.9 | element 13, asphere |
| 23 | -96.071 | 2.38 | air | asphere |
| 24 | -28.506 | 4.59 | 1.497 / 81.5 | element 14 |
| 25 | -21.803 | 17.29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -2.88105 | 4.13105E-05 | -1.31037E-07 | 2.78457E-10 | -3.61787E-13 | 2.38355E-16 |
| 2 | -0.487711 | 2.35558E-05 | 1.88364E-07 | -6.66822E-10 | -8.2764E-12 | 6.41862E-15 |
| 22 | -5.35923 | -8.06317E-05 | -1.66406E-07 | 3.00434E-09 | -3.24408E-11 | 1.13006E-13 |
| 23 | -527.82 | -5.82046E-05 | 6.81299E-07 | -4.15659E-09 | 1.42969E-11 | -1.59805E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.42 | mm | 0.0577 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 17.29 | mm | 0.0692 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 56.32 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
