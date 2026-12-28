# Zoom lens, 11 elements, 14.43 to 29.1 mm, f/4.1 to 6.16

- lens: US12809138B2/example-12
- source: US12809138B2
- example: Numerical Example 12, TABLE-US-00012 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.43 to 29.1
- f_number: 4.1 to 6.16
- half_field_deg: 43.42 to 25.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, and image pickup apparatus having
the same". It has 11 elements and 4 aspheric surfaces. The focal length is 14.43 to 29.1 mm at f/4.1
to 6.16, with a half field of 43.42 to 25.14 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d19 | d21 |
|---|---|---|---|---|---|---|
| 1 | 14.43 | 4.1 | 43.42 | 16.17 | 1.57 | 6.72 |
| 2 | 20.17 | 5 | 34.11 | 8.49 | 0.8 | 15.18 |
| 3 | 29.1 | 6.16 | 25.14 | 0.8 | 3.54 | 20.12 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 333.322 | 1 | 1.59145 / 68.4 | element 1 |
| 2 | 14.457 | 2.17 | air |  |
| 3 | 16.664 | 1.75 | 1.5311 / 55.9 | element 2, asphere |
| 4 | 13.429 | 3.12 | air | asphere |
| 5 | 72.731 | 0.99 | 1.4383 / 95 | element 3 |
| 6 | 15.506 | 1.36 | air |  |
| 7 | 18.208 | 3.08 | 1.80652 / 46.7 | element 4 |
| 8 | 82.353 | 2.05 | air |  |
| 9 | -59.712 | 1 | 1.43846 / 94.8 | element 5 |
| 10 | 1265.032 | d10 | air |  |
| 11 | 16.222 | 1.79 | 1.69462 / 57.7 | element 6 |
| 12 | -120.338 | 0.8 | air |  |
| 13 | infinity | 0.8 | air | stop |
| 14 | 8.92 | 1.59 | 1.51616 / 79.3 | element 7 |
| 15 | 24.467 | 0.35 | air |  |
| 16 | -291.423 | 1 | 1.60753 / 37.9 | element 8 |
| 17 | 7.73 | 2.37 | air |  |
| 18 | 15.894 | 1.71 | 1.43787 / 95.3 | element 9 |
| 19 | -25.062 | d19 | air |  |
| 20 | -20.249 | 1.28 | 1.5311 / 55.9 | element 10, asphere |
| 21 | -67.405 | d21 | air | asphere |
| 22 | 1468.914 | 4.86 | 1.49667 / 81.9 | element 11 |
| 23 | -26.178 | 13.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.53281E-04 | 1.08426E-06 | -4.18904E-09 |
| 4 | 0 | -2.14777E-04 | 1.34839E-06 | -7.81236E-09 |
| 20 | 0 | 6.82662E-04 | -2.35509E-06 | -8.17593E-08 |
| 21 | 0 | 7.1447E-04 | -3.68516E-06 | -2.76365E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.43 | mm | 0.0577 | printed | TABLE-US-00012 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.1 | mm | 0.0524 | printed | TABLE-US-00012 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.42 deg, position 1 | 11.46 | mm | 0.229 | printed | TABLE-US-00012 or the text next to it |
| f_2 | focal length | position 2 | 20.17 | mm | 0.0807 | printed | TABLE-US-00012 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.1 | mm | 0.0524 | printed | TABLE-US-00012 or the text next to it |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | TABLE-US-00012 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 13.1 | mm | 0.0524 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
