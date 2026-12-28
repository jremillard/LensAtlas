# Zoom lens, 11 elements, 20.804 to 57.627 mm, f/3.5 to 5.66

- lens: US11899190B2/example-4
- source: US11899190B2
- example: Example 4, TABLE-US-00019 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.804 to 57.627
- f_number: 3.5 to 5.66
- half_field_deg: 46.45 to 20.28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, image capture device, and camera system". It has 11 elements and 4 aspheric surfaces. The
focal length is 20.804 to 57.627 mm at f/3.5 to 5.66, with a half field of 46.45 to 20.28 degrees.
The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d9 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 20.8042 | 3.50109 | 46.4451 | 0.5 | 20.1234 | 3.0881 | 10.9833 |
| 2 | 34.6249 | 4.41409 | 31.8646 | 8.6233 | 8.4778 | 5.134 | 20.7048 |
| 3 | 57.6268 | 5.65525 | 20.2816 | 24.1729 | 2.4597 | 5.891 | 36.2704 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.8276 | 4.2468 | 1.58913 / 61.3 | element 1 |
| 2 | 331.7301 | d2 | air |  |
| 3 | 53.606 | 1.1 | 2.001 / 29.1 | element 2 |
| 4 | 14.9011 | 9.2528 | air |  |
| 5 | -63.5428 | 3.575 | 1.59283 / 68.6 | element 3 |
| 6 | 17.8668 | 8.74 | 1.85883 / 30 | element 4 |
| 7 | -46.6985 | 0.4616 | air |  |
| 8 | -37.1741 | 0.8 | 1.834 / 37.3 | element 5 |
| 9 | 311.0603 | d9 | air |  |
| 10 | infinity | 1.4 | air | stop |
| 11 | 18.5638 | 3.54 | 1.80998 / 40.9 | element 6, asphere |
| 12 | 90.8299 | 1.8565 | air | asphere |
| 13 | 41.5567 | 3.2327 | 1.497 / 81.6 | element 7 |
| 14 | -41.5567 | 1.2184 | air |  |
| 15 | -1357.3592 | 0.6 | 1.85 / 32.4 | element 8 |
| 16 | 9.8107 | 4.876 | 1.59283 / 68.6 | element 9 |
| 17 | -33.1712 | d17 | air |  |
| 18 | -27.4357 | 1.4948 | 1.58313 / 59.5 | element 10, asphere |
| 19 | 191.0158 | d19 | air | asphere |
| 20 | -47.867 | 2.7387 | 1.92286 / 20.9 | element 11 |
| 21 | -34.3471 | 22.0525 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 11 | 0 | 1.1877E-05 | -1.36194E-07 | 3.5336E-09 | -4.08877E-12 | -1.76149E-13 | 0 |
| 12 | 0 | 4.53798E-05 | -2.77454E-07 | 8.46457E-09 | -5.88179E-11 | 0 | 0 |
| 18 | 0 | 2.45719E-04 | -4.54997E-06 | 8.76814E-08 | -1.13094E-09 | 7.6102E-12 | -1.04239E-14 |
| 19 | 0 | 2.44105E-04 | -3.68164E-06 | 4.71067E-08 | -2.84536E-10 | -1.57769E-12 | 2.4858E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.8042 | mm | 0.0832 | printed | TABLE-US-00019 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.4451 deg, position 1 | 19.6 | mm | 0.392 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 34.6249 | mm | 0.138 | printed | TABLE-US-00019 or the text next to it |
| f_3 | focal length | position 3 | 57.6268 | mm | 0.231 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
