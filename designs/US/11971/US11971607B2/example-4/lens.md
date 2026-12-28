# Camera lens, 18 elements, 24.74 mm, f/1.24

- lens: US11971607B2/example-4
- source: US11971607B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.74
- f_number: 1.24
- half_field_deg: 41.17
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus".
It has 18 elements and 2 aspheric surfaces. The focal length is 24.74 mm at f/1.24, with a half
field of 41.17 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.17 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.059 | 3 | 1.58313 / 59.4 | element 1 |
| 2 | 26.502 | 5.44 | air | asphere |
| 3 | 47.172 | 1.8 | 1.65844 / 50.9 | element 2 |
| 4 | 25.291 | 5.99 | air |  |
| 5 | 56.673 | 5.29 | 2.0509 / 26.9 | element 3 |
| 6 | -365.182 | 1.7 | 1.497 / 81.5 | element 4 |
| 7 | 28.121 | 9.81 | air |  |
| 8 | -31.467 | 1.6 | 1.6727 / 32.1 | element 5 |
| 9 | -66.341 | 0.2 | air |  |
| 10 | 3316.11 | 1.7 | 1.71736 / 29.5 | element 6 |
| 11 | 33.562 | 10.28 | 1.83481 / 42.7 | element 7 |
| 12 | -63.767 | 6.46 | air |  |
| 13 | 83.416 | 7.5 | 1.83481 / 42.7 | element 8 |
| 14 | -79.688 | 0.15 | air |  |
| 15 | 60.729 | 4.83 | 1.59522 / 67.7 | element 9 |
| 16 | -209.237 | 1.5 | 1.738 / 32.3 | element 10 |
| 17 | 39.046 | 5.25 | air |  |
| 18 | infinity | 8.71 | air | stop |
| 19 | -34.967 | 6.32 | 1.43875 / 94.7 | element 11 |
| 20 | -18.606 | 1.4 | 1.738 / 32.3 | element 12 |
| 21 | -55.555 | 0.2 | air |  |
| 22 | 48.077 | 11.14 | 1.43875 / 94.7 | element 13 |
| 23 | -39.194 | 0.2 | air |  |
| 24 | 152.779 | 5.38 | 1.85135 / 40.1 | element 14, asphere |
| 25 | -68.287 | 1.18 | air |  |
| 26 | 69.69 | 5.19 | 1.92286 / 20.9 | element 15 |
| 27 | -193.154 | 1.7 | 1.738 / 32.3 | element 16 |
| 28 | 26.395 | 2.09 | air |  |
| 29 | 34.751 | 12.93 | 1.43875 / 94.7 | element 17 |
| 30 | -39.169 | 1.6 | 1.834 / 37.2 | element 18 |
| 31 | -655.657 | 13.45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -2.05881E-06 | -5.00184E-09 | -2.62387E-12 | 8.51559E-15 | -2.42125E-17 |
| 24 | 0 | -6.24099E-06 | -7.48924E-10 | -2.25523E-12 | -3.99031E-15 | 1.50873E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.74 | mm | 0.099 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.45 | mm | 0.0538 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.17 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
