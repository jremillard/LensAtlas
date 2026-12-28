# Wide-angle lens, 15 elements, 10.101 mm, f/1.77

- lens: US12468118B2/example-2
- source: US12468118B2
- example: Example 2, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.101
- f_number: 1.77
- half_field_deg: 47.59
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging
optical system, image capture device, and camera system". It has 15 elements and 4 aspheric
surfaces. The focal length is 10.101 mm at f/1.77, with a half field of 47.59 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.5937 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.2649 | 1.3 | 1.8042 / 46.5 | element 1 |
| 2 | 11.1465 | 3.496 | air |  |
| 3 | 10.3202 | 2.6 | 1.5338 / 55.6 | element 2, asphere |
| 4 | 6.6667 | 3.9467 | air | asphere |
| 5 | 16.2972 | 0.8 | 1.59283 / 68.6 | element 3 |
| 6 | 9.8292 | 3.3438 | air |  |
| 7 | infinity | 0.7 | 1.59349 / 67 | element 4 |
| 8 | 9.0944 | 0.01 | 1.56732 / 42.8 | element 5 |
| 9 | 9.0944 | 6 | 1.59605 / 30.4 | element 6 |
| 10 | -69.9807 | 0.9771 | air |  |
| 11 | 34.56 | 3.5 | 1.75211 / 25 | element 7 |
| 12 | 92.7024 | 2.4 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 37.0798 | 1 | 2.001 / 29.1 | element 8 |
| 15 | 11.078 | 0.01 | 1.56732 / 42.8 | element 9 |
| 16 | 11.078 | 6.3518 | 1.55032 / 75.5 | element 10 |
| 17 | -17.7127 | 0.2 | air |  |
| 18 | 27.2367 | 6.611 | 1.55332 / 71.7 | element 11, asphere |
| 19 | -15.0725 | 1.1964 | air | asphere |
| 20 | 64.594 | 2.5323 | 1.94595 / 18 | element 12 |
| 21 | -29.2631 | 0.01 | 1.56732 / 42.8 | element 13 |
| 22 | -29.2631 | 0.6 | 1.84666 / 23.8 | element 14 |
| 23 | 13.4692 | 5.2129 | air |  |
| 24 | 41.7642 | 2.3719 | 1.8481 / 47.1 | element 15 |
| 25 | -171.1809 | 10.43 | air |  |
| 26 | infinity | 4.2 | 1.5168 / 64.2 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.639282 | -6.33076E-05 | 6.46097E-07 | -1.37477E-08 | 1.58888E-10 | -5.96355E-13 |
| 4 | -0.716748 | -9.64329E-05 | 7.9978E-07 | -6.15563E-08 | 9.76937E-10 | -6.64285E-12 |
| 18 | 0 | -5.72968E-05 | 2.40616E-07 | -1.28042E-08 | 1.77443E-10 | -1.16431E-12 |
| 19 | 0 | 1.13409E-05 | -1.79265E-09 | -1.0868E-08 | 1.43512E-10 | -8.96872E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.1013 | mm | 0.0404 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 47.5937 deg | 10 | mm | 0.2 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
