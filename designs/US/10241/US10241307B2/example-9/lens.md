# Telephoto lens, 19 elements, 391.96 mm, f/4.08

- lens: US10241307B2/example-9
- source: US10241307B2
- example: Example 9, TABLE-US-00009 in text.md
- type: telephoto lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 391.96
- f_number: 4.08
- half_field_deg: 1.61
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Image forming lens system and image pickup
apparatus including the same". It has 19 elements and one aspheric surface. The focal length is
391.96 mm at f/4.08, with a half field of 1.61 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.61 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 177.711 | 10 | 1.48749 / 70.23 | element 1 |
| 2 | 793.26 | 2 | air |  |
| 3 | 78.98 | 16.43 | 1.497 / 81.54 | element 2 |
| 4 | 299.016 | 0.6 | 1.594 / 37 | element 3 |
| 5 | 179.309 | 50.95 | air | asphere |
| 6 | 97.48 | 3.2 | 1.883 / 40.76 | element 4 |
| 7 | 46.776 | 11 | 1.43875 / 94.66 | element 5 |
| 8 | 180.78 | 0.49 | air |  |
| 9 | 58.028 | 9.8 | 1.43875 / 94.66 | element 6 |
| 10 | -139.658 | 2.9 | 1.7725 / 49.6 | element 7 |
| 11 | 94.709 | 24.89 | air |  |
| 12 | 141.605 | 7.8 | 1.71736 / 29.52 | element 8 |
| 13 | -56.955 | 2 | 1.91082 / 35.25 | element 9 |
| 14 | -319.657 | 6.32 | air |  |
| 15 | infinity | 21.38 | air | stop |
| 16 | 82.322 | 2.1 | 1.8081 / 22.76 | element 10 |
| 17 | 1055.833 | 0.8 | 1.713 / 53.87 | element 11 |
| 18 | 27.027 | 25.46 | air |  |
| 19 | 32.29 | 5.4 | 1.43875 / 94.66 | element 12 |
| 20 | -136.369 | 3.91 | air |  |
| 21 | 73.473 | 2.45 | 1.92286 / 20.88 | element 13 |
| 22 | -303.723 | 0.9 | 1.618 / 63.4 | element 14 |
| 23 | 17.128 | 3.92 | air |  |
| 24 | -30.056 | 0.9 | 1.6968 / 55.53 | element 15 |
| 25 | 3912.663 | 3.31 | air |  |
| 26 | 38.071 | 5.66 | 1.74951 / 35.33 | element 16 |
| 27 | -35.888 | 1.8 | 1.92286 / 20.88 | element 17 |
| 28 | 99.292 | 0.3 | air |  |
| 29 | 57.696 | 8.63 | 1.69895 / 30.13 | element 18 |
| 30 | -21.8 | 2.3 | 1.92286 / 20.88 | element 19 |
| 31 | -41.571 | 32.97 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 2.72668E-09 | -4.53214E-13 | -1.03931E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 391.96 | mm | 1.57 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 5, A4. The table gives -2.72668E-09, and this file uses 2.72668E-09
  (another sign). Of all changes of one number it makes the picture sharpest: the blur on the axis
  is about 76 times smaller, and over the field about 12 times.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
