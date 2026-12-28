# Camera lens, 13 elements, 34.3 mm, f/1.45

- lens: US10067322B2/example-4
- source: US10067322B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.3
- f_number: 1.45
- half_field_deg: 32.24
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system, and optical apparatus
including the same". It has 13 elements and 2 aspheric surfaces. The focal length is 34.3 mm at
f/1.45, with a half field of 32.24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.24 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 480.322 | 2.82 | 1.6727 / 32.1 | element 1 |
| 2 | 36.983 | 6.74 | air |  |
| 3 | 119.552 | 2.46 | 1.51742 / 52.4 | element 2 |
| 4 | 42.361 | 5.06 | air |  |
| 5 | 90.295 | 4.27 | 1.90366 / 31.3 | element 3 |
| 6 | -18601.026 | 0.15 | air |  |
| 7 | 93.603 | 3.43 | 1.58313 / 59.4 | element 4 |
| 8 | 39.044 | 4.01 | air | asphere |
| 9 | 62.996 | 5.5 | 1.91082 / 35.3 | element 5 |
| 10 | -756.556 | 5.93 | air |  |
| 11 | 37.467 | 5.79 | 1.83481 / 42.7 | element 6 |
| 12 | 779.999 | 3.27 | air |  |
| 13 | 72.301 | 2.99 | 1.59522 / 67.7 | element 7 |
| 14 | -1236.876 | 1.5 | 1.72825 / 28.5 | element 8 |
| 15 | 28.912 | 8.6 | air |  |
| 16 | infinity | 7.36 | air | stop |
| 17 | -18.879 | 1.64 | 1.84666 / 23.8 | element 9 |
| 18 | 197.444 | 1.21 | 1.69934 / 26.4 | element 10 |
| 19 | -209.968 | 3.9 | 1.91082 / 35.3 | element 11 |
| 20 | -42.029 | 0.27 | air |  |
| 21 | 92.376 | 7.48 | 1.59522 / 67.7 | element 12 |
| 22 | -33.657 | 0.15 | air |  |
| 23 | -106.635 | 3.88 | 1.854 / 40.4 | element 13, asphere |
| 24 | -41.586 | 39.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -3.29635E-06 | -1.06088E-09 | -8.0989E-12 | 1.33588E-14 | -9.4924E-18 |
| 23 | 0 | -6.98994E-06 | -7.36799E-10 | -7.33127E-12 | 6.43354E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.3 | mm | 0.137 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 39.05 | mm | 0.156 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.24 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
