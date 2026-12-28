# Zoom lens, 17 elements, 9.27 to 17.46 mm, f/4.12

- lens: US11372219B2/example-1
- source: US11372219B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.27 to 17.46
- f_number: 4.12
- half_field_deg: 66.8 to 51.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 17 elements and 3 aspheric surfaces. The focal length is 9.27 to 17.46 mm at
f/4.12, with a half field of 66.8 to 51.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d12 | d13 | d19 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 9.27 | 4.12 | 66.8 | 26.03 | 1.74 | 2.57 | 3.78 |
| 2 | 15.01 | 4.12 | 55.25 | 9.3 | 1.5 | 2.81 | 15.38 |
| 3 | 17.46 | 4.12 | 51.1 | 5.63 | 1.29 | 3.02 | 20.36 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.458 | 2.9 | 1.804 / 46.6 | element 1 |
| 2 | 21.248 | 9.83 | air | asphere |
| 3 | 38.785 | 2.3 | 1.497 / 81.5 | element 2 |
| 4 | 26.035 | 6.13 | air |  |
| 5 | 31.722 | 2.1 | 2.00069 / 25.5 | element 3, asphere |
| 6 | 18.751 | 6.88 | air |  |
| 7 | 67.844 | 1.3 | 2.0509 / 26.9 | element 4 |
| 8 | 21.412 | 7.04 | air |  |
| 9 | -40.538 | 1.15 | 1.59522 / 67.7 | element 5 |
| 10 | 113.373 | 0.15 | air |  |
| 11 | 41.751 | 5.82 | 1.85478 / 24.8 | element 6 |
| 12 | -54.444 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 29.425 | 0.65 | 1.95906 / 17.5 | element 7 |
| 15 | 12.383 | 5.58 | 1.85025 / 30.1 | element 8 |
| 16 | -479.967 | 0.63 | air |  |
| 17 | -43.276 | 0.65 | 1.883 / 40.8 | element 9 |
| 18 | 15.694 | 4.25 | 1.92286 / 20.9 | element 10 |
| 19 | -144.898 | d19 | air |  |
| 20 | 15.094 | 0.95 | 2.0509 / 26.9 | element 11 |
| 21 | 11.832 | 6.44 | 1.497 / 81.5 | element 12 |
| 22 | -58.021 | 0.15 | air |  |
| 23 | 17.203 | 0.95 | 2.0509 / 26.9 | element 13 |
| 24 | 9.945 | 8.78 | 1.497 / 81.5 | element 14 |
| 25 | -41.419 | 0.77 | air |  |
| 26 | -22.608 | 1.39 | 1.90043 / 37.4 | element 15 |
| 27 | 18.717 | 8.38 | 1.497 / 81.5 | element 16 |
| 28 | -31.438 | d28 | air | asphere |
| 29 | -53.451 | 4.29 | 1.804 / 46.6 | element 17 |
| 30 | -31.058 | 13.49 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.642079 | -1.67651E-06 | -1.30501E-08 | 4.21956E-11 | -1.01055E-13 | 9.31274E-17 | -3.1145E-20 |
| 5 | 0 | -1.266E-05 | 1.7215E-08 | -1.25479E-10 | 3.20866E-13 | -3.46049E-16 | 1.2267E-19 |
| 28 | 0 | 3.4113E-05 | 2.90832E-08 | 6.35358E-10 | -1.40125E-11 | 7.64931E-14 | -1.99974E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.27 | mm | 0.0371 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.49 | mm | 0.054 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 66.8 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 15.01 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.49 | mm | 0.054 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 55.25 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 17.46 | mm | 0.0698 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 13.49 | mm | 0.054 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 51.1 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
