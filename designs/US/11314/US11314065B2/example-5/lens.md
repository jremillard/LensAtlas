# Zoom lens, 13 elements, 6.09 to 119.98 mm, f/2.06 to 4.12

- lens: US11314065B2/example-5
- source: US11314065B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.09 to 119.98
- f_number: 2.06 to 4.12
- half_field_deg: 36.6 to 2.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
13 elements and 2 aspheric surfaces. The focal length is 6.09 to 119.98 mm at f/2.06 to 4.12, with a
half field of 36.6 to 2.14 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.09 | 2.06 | 36.6 | 1.24 | 32.66 | 10.87 | 1.52 | 12.6 |
| 2 | 40.53 | 3.6 | 6.36 | 33.78 | 2.13 | 4.44 | 3.34 | 25.21 |
| 3 | 119.98 | 4.12 | 2.14 | 50 | 1.6 | 1.4 | 16.08 | 8.53 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.766 | 1.18 | 1.90366 / 31.3 | element 1 |
| 2 | 44.141 | 4.36 | 1.497 / 81.5 | element 2 |
| 3 | -281.156 | 0.17 | air |  |
| 4 | 38.91 | 2.93 | 1.497 / 81.5 | element 3 |
| 5 | 114.261 | d5 | air |  |
| 6 | -1090.414 | 0.69 | 1.90366 / 31.3 | element 4 |
| 7 | 10.714 | 4.46 | air |  |
| 8 | -28.296 | 2.05 | 1.963 / 24.1 | element 5 |
| 9 | -14.209 | 0.6 | 1.804 / 46.5 | element 6 |
| 10 | 30.405 | 0.17 | air |  |
| 11 | 21.655 | 2.43 | 1.963 / 24.1 | element 7 |
| 12 | -2310.216 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 9.876 | 3.84 | 1.58313 / 59.4 | element 8, asphere |
| 15 | -215.273 | 2.9 | air | asphere |
| 16 | 32.417 | 0.6 | 1.9165 / 31.6 | element 9 |
| 17 | 8.96 | 3.19 | air |  |
| 18 | 16.739 | 2.17 | 1.497 / 81.5 | element 10 |
| 19 | -43.497 | d19 | air |  |
| 20 | 25.111 | 1.73 | 1.60342 / 38 | element 11 |
| 21 | -74.016 | 1 | air |  |
| 22 | -18.806 | 0.6 | 1.59551 / 39.2 | element 12 |
| 23 | 14.015 | 0.17 | air |  |
| 24 | 14.143 | 4.01 | 1.48749 / 70.2 | element 13 |
| 25 | -15.505 | d25 | air |  |
| 26 | infinity | 0.92 | 1.51633 / 64.1 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 14 | -0.438342 | -1.90277E-05 |
| 15 | 0 | 1.61436E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.09 | mm | 0.0244 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 14.21 | mm | 0.0568 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.6 deg, position 1 | 3.93 | mm | 0.0786 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 40.53 | mm | 0.162 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 26.82 | mm | 0.107 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 119.98 | mm | 0.48 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 10.14 | mm | 0.06 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
