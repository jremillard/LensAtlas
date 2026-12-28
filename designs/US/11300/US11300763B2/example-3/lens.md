# Telephoto lens, 17 elements, 390.15 mm, f/2.91

- lens: US11300763B2/example-3
- source: US11300763B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 390.15
- f_number: 2.91
- half_field_deg: 3.17
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus".
It has 17 elements and one aspheric surface. The focal length is 390.15 mm at f/2.91, with a half
field of 3.17 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.17 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 204.916 | 17.53 | 1.497 / 81.5 | element 1, asphere |
| 2 | -560.323 | 155.11 | air |  |
| 3 | 55.653 | 11.71 | 1.43387 / 95.1 | element 2 |
| 4 | -906.488 | 0.3 | air |  |
| 5 | 603.672 | 1.8 | 1.85478 / 24.8 | element 3 |
| 6 | 39.895 | 0.61 | air |  |
| 7 | 40.089 | 10.35 | 1.43387 / 95.1 | element 4 |
| 8 | 274.117 | 7.48 | air |  |
| 9 | 46.77 | 7.05 | 1.89286 / 20.4 | element 5 |
| 10 | 305.115 | 0.2 | air |  |
| 11 | 171.992 | 1.5 | 1.804 / 46.5 | element 6 |
| 12 | 30.98 | 8.16 | 1.43875 / 94.7 | element 7 |
| 13 | 225.443 | 1.74 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 966.501 | 1.3 | 1.7432 / 49.3 | element 8 |
| 16 | 45.459 | 20.37 | air |  |
| 17 | 328.466 | 2.73 | 1.51742 / 52.4 | element 9 |
| 18 | -94.698 | 2 | air |  |
| 19 | 129.182 | 4.24 | 1.8061 / 33.3 | element 10 |
| 20 | -54.881 | 1.4 | 1.53775 / 74.7 | element 11 |
| 21 | 42.446 | 4.86 | air |  |
| 22 | -58.304 | 1.4 | 1.76385 / 48.5 | element 12 |
| 23 | 59.365 | 2.69 | air |  |
| 24 | 61.179 | 7.92 | 1.66565 / 35.6 | element 13 |
| 25 | -39.245 | 1.7 | 1.43875 / 94.7 | element 14 |
| 26 | 83.633 | 3.65 | air |  |
| 27 | 72.159 | 8.81 | 1.66565 / 35.6 | element 15 |
| 28 | -40.604 | 1.8 | 1.94595 / 18 | element 16 |
| 29 | -506.009 | 15.98 | air |  |
| 30 | 83.596 | 3.31 | 1.85478 / 24.8 | element 17 |
| 31 | 263.097 | 38.43 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.26814E-08 | -5.40105E-13 | 3.39277E-18 | -9.9534E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 390.15 | mm | 1.56 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.43 | mm | 0.195 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 3.17 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
