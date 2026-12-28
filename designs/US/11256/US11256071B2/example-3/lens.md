# Camera lens, 15 elements, 51.18 mm, f/1.24

- lens: US11256071B2/example-3
- source: US11256071B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.18
- f_number: 1.24
- half_field_deg: 22.92
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Lens apparatus and imaging system including
the same". It has 15 elements and 3 aspheric surfaces. The focal length is 51.18 mm at f/1.24, with
a half field of 22.92 degrees.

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
- Half field: 22.92 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.899 | 8.9 | 1.804 / 46.6 | element 1, asphere |
| 2 | -67.718 | 1.64 | 1.68893 / 31.1 | element 2 |
| 3 | 47.472 | 0.2 | air |  |
| 4 | 40.92 | 7.47 | 2.001 / 29.1 | element 3 |
| 5 | 1429.704 | 0.4 | air |  |
| 6 | 72.656 | 1.4 | 1.6134 / 44.3 | element 4 |
| 7 | 24.711 | 6.8 | air |  |
| 8 | -324.647 | 5.8 | 1.91082 / 35.3 | element 5 |
| 9 | -31.915 | 1.9 | 1.738 / 32.3 | element 6 |
| 10 | 298.008 | 3.1 | air |  |
| 11 | infinity | 2.9 | air | stop |
| 12 | -63.639 | 9.2 | 1.497 / 81.5 | element 7 |
| 13 | -19.466 | 1.29 | 1.738 / 32.3 | element 8 |
| 14 | -73.147 | 0.44 | air |  |
| 15 | 307.461 | 7.29 | 1.76385 / 48.5 | element 9 |
| 16 | -33.624 | 1.28 | 1.66565 / 35.6 | element 10 |
| 17 | 109.612 | 1.79 | air |  |
| 18 | 244.351 | 7.96 | 1.883 / 40.8 | element 11, asphere |
| 19 | -42.656 | 1 | air |  |
| 20 | 52.456 | 8.77 | 1.883 / 40.8 | element 12 |
| 21 | -63.325 | 1.54 | 1.59551 / 39.2 | element 13 |
| 22 | 37.881 | 7.14 | air |  |
| 23 | -60.219 | 1.21 | 1.673 / 38.1 | element 14 |
| 24 | 84.63 | 4.8 | 1.804 / 46.6 | element 15 |
| 25 | -271.123 | 14.78 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.87321E-06 | -2.04579E-09 | 5.76182E-12 | -1.07978E-14 | 8.19265E-18 |
| 18 | 0 | -1.48368E-06 | 1.04147E-08 | -6.04874E-11 | 1.7441E-13 | -1.93793E-16 |
| 25 | 0 | 2.137E-06 | 1.42005E-08 | -5.68578E-11 | 1.36417E-13 | -1.25415E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.18 | mm | 0.205 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 14.78 | mm | 0.0591 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.92 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
