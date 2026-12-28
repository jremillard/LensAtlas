# Zoom lens, 13 elements, 28.84 to 67.9 mm, f/2.91

- lens: US11835698B2/example-5
- source: US11835698B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 67.9
- f_number: 2.91
- half_field_deg: 32.65 to 17.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 13 elements and 2 aspheric surfaces. The focal length is 28.84 to 67.9 mm at
f/2.91, with a half field of 32.65 to 17.67 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.84 | 2.91 | 32.65 | 51.62 | 8.53 | 7.27 | 2.66 | 10.08 | 14.84 |
| 2 | 39.87 | 2.91 | 28.07 | 30.19 | 10.73 | 5.07 | 1.59 | 13.54 | 20.01 |
| 3 | 67.9 | 2.91 | 17.67 | 0.78 | 14.84 | 0.95 | 3.99 | 15.88 | 28.77 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -670.741 | 1.75 | 1.804 / 46.6 | element 1 |
| 2 | 37.1 | 9.98 | air |  |
| 3 | 57.526 | 2.56 | 1.98612 / 16.5 | element 2 |
| 4 | 80.942 | d4 | air |  |
| 5 | 55.761 | 1 | 1.68893 / 31.1 | element 3 |
| 6 | 31.691 | 7.27 | 1.72916 / 54.7 | element 4 |
| 7 | -89.018 | 0.12 | air |  |
| 8 | 28.507 | 1.87 | 1.497 / 81.5 | element 5 |
| 9 | 32.548 | d9 | air |  |
| 10 | -45.683 | 1 | 1.63636 / 35.4 | element 6 |
| 11 | 193.361 | d11 | air |  |
| 12 | 35.34 | 5.48 | 2.00069 / 25.5 | element 7 |
| 13 | -236.182 | 0.49 | air |  |
| 14 | infinity | 2.34 | air | stop |
| 15 | -104.119 | 1.15 | 1.85478 / 24.8 | element 8 |
| 16 | 19.312 | 6.73 | 1.497 / 81.5 | element 9 |
| 17 | -66.325 | 0.15 | air |  |
| 18 | 42.684 | 2.91 | 1.72916 / 54.7 | element 10 |
| 19 | -223.15 | d19 | air |  |
| 20 | -64.63 | 0.95 | 1.60342 / 38 | element 11 |
| 21 | 35.092 | d21 | air |  |
| 22 | -93.365 | 2.3 | 1.5311 / 55.9 | element 12, asphere |
| 23 | -10000 | 0.15 | air | asphere |
| 24 | 155.537 | 3 | 1.95906 / 17.5 | element 13 |
| 25 | -135.592 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 22 | 0 | -1.03705E-04 | 1.85435E-07 | 3.55118E-10 | -1.06687E-11 | 3.80401E-14 |
| 23 | 0 | -9.10151E-05 | 2.5048E-07 | -4.8916E-10 | -1.47203E-12 | 7.39486E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.84 | mm | 0.0594 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.65 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 39.87 | mm | 0.159 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.01 | mm | 0.08 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 28.77 | mm | 0.115 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih_1` (calculated 16.3818): printed wide-end image height 21.64 is
  inconsistent with the half angle 32.65 (f tan = 18.5, as examples 2-4 print 18.50); traced chief
  ray gives 16.4 before electronic distortion correction.
