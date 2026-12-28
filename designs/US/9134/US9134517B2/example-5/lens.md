# Zoom lens, 13 elements, 12.62 to 100.96 mm, f/4.13 to 7.27

- lens: US9134517B2/example-5
- source: US9134517B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.62 to 100.96
- f_number: 4.13 to 7.27
- half_field_deg: 45.65 to 6.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 3 aspheric surfaces. The focal length is 12.62 to 100.96 mm at f/4.13
to 7.27, with a half field of 45.65 to 6.21 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d20 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 12.62 | 4.13 | 45.645 | 0.5 | 25.37 | 1.53 | 4.32 |
| 2 | 36.35 | 6.02 | 16.755 | 14.85 | 9.45 | 4.93 | 13.91 |
| 3 | 100.96 | 7.27 | 6.215 | 31.75 | 0.5 | 8.05 | 17.29 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.355 | 2.1 | 1.80518 / 25.42 | element 1 |
| 2 | 44.575 | 0.2 | air |  |
| 3 | 45.076 | 5.31 | 1.497 / 81.61 | element 2 |
| 4 | 698.216 | 0.15 | air |  |
| 5 | 40.534 | 3.9 | 1.72916 / 54.68 | element 3 |
| 6 | 145.355 | d6 | air |  |
| 7 | 193.795 | 0.9 | 1.883 / 40.8 | element 4 |
| 8 | 11.397 | 5.66 | air |  |
| 9 | -34.539 | 0.9 | 1.883 / 40.8 | element 5 |
| 10 | 111.611 | 0.82 | air |  |
| 11 | 26.561 | 2.93 | 1.94595 / 17.98 | element 6 |
| 12 | -218.721 | 0.56 | air |  |
| 13 | -150.173 | 0.9 | 2.001 / 29.14 | element 7 |
| 14 | 93.211 | d14 | air |  |
| 15 | 13.485 | 2.86 | 1.58313 / 59.38 | element 8, asphere |
| 16 | -47.246 | 2 | air | asphere |
| 17 | infinity | 2 | air | stop |
| 18 | 18.144 | 0.9 | 1.90366 / 31.32 | element 9 |
| 19 | 8.091 | 3.37 | 1.497 / 81.61 | element 10 |
| 20 | -22.66 | d20 | air |  |
| 21 | 32.071 | 0.9 | 1.59522 / 67.74 | element 11 |
| 22 | 9.81 | 2.39 | air |  |
| 23 | -17.577 | 1 | 1.52542 / 55.78 | element 12, asphere |
| 24 | -52.918 | d24 | air |  |
| 25 | -386.955 | 5.24 | 1.497 / 81.61 | element 13 |
| 26 | -19.17 | 12.84 | air |  |
| 27 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | -1.285 | 2.45565E-05 | 1.02426E-07 | -5.38572E-10 |
| 16 | 0 | 5.69837E-05 | -7.80434E-08 | -4.44652E-10 |
| 23 | 0 | -3.10105E-05 | 1.69209E-07 | 2.39462E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.62 | mm | 0.0505 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.645 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 36.35 | mm | 0.145 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.755 deg, position 2 | 11.15 | mm | 0.223 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 100.96 | mm | 0.404 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.215 deg, position 3 | 11.15 | mm | 0.223 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
