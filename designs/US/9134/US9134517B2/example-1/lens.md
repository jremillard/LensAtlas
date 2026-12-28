# Zoom lens, 12 elements, 12.62 to 100.96 mm, f/4 to 6.89

- lens: US9134517B2/example-1
- source: US9134517B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.62 to 100.96
- f_number: 4 to 6.89
- half_field_deg: 45.75 to 6.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 12 elements and 5 aspheric surfaces. The focal length is 12.62 to 100.96 mm at f/4 to
6.89, with a half field of 45.75 to 6.17 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 12.62 | 4 | 45.75 | 0.88 | 23.99 | 3.27 | 6.21 |
| 2 | 35.64 | 5.87 | 17.1 | 15.02 | 9.08 | 8.2 | 14.8 |
| 3 | 100.96 | 6.89 | 6.165 | 33 | 0.5 | 12.07 | 16.37 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70 | 1.2 | 1.80518 / 25.42 | element 1 |
| 2 | 41.946 | 5.69 | 1.497 / 81.61 | element 2 |
| 3 | 394.498 | 0.29 | air |  |
| 4 | 36.955 | 4.08 | 1.72916 / 54.68 | element 3 |
| 5 | 96.144 | d5 | air |  |
| 6 | 158.252 | 1 | 1.91082 / 35.25 | element 4 |
| 7 | 10.322 | 5.49 | air |  |
| 8 | -36.151 | 1 | 1.88202 / 37.22 | element 5, asphere |
| 9 | 111.381 | 0.61 | air | asphere |
| 10 | 39.405 | 3.31 | 1.94595 / 17.98 | element 6 |
| 11 | -31.318 | 0.95 | air |  |
| 12 | -22 | 1 | 2.001 / 29.14 | element 7 |
| 13 | -59.444 | d13 | air |  |
| 14 | 13.134 | 2.93 | 1.58313 / 59.38 | element 8, asphere |
| 15 | -42.869 | 2 | air | asphere |
| 16 | infinity | 2 | air | stop |
| 17 | 24.943 | 1 | 1.90366 / 31.32 | element 9 |
| 18 | 8.272 | 3.33 | 1.497 / 81.61 | element 10 |
| 19 | -24.256 | d19 | air |  |
| 20 | -42.337 | 1 | 1.58313 / 59.38 | element 11 |
| 21 | 17.379 | d21 | air | asphere |
| 22 | -156.382 | 3.75 | 1.61881 / 63.85 | element 12 |
| 23 | -21.762 | 13.76 | air |  |
| 24 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 25 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -7.12036E-07 | -1.71159E-07 | -1.97238E-09 |
| 9 | 0 | -2.79307E-05 | -2.70047E-07 | -1.73748E-09 |
| 14 | -1.266 | 2.64892E-05 | 3.12929E-08 | 0 |
| 15 | 0 | 4.69689E-05 | -1.2852E-07 | 0 |
| 21 | -1.371 | 5.1361E-05 | -5.40004E-07 | 5.51568E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.62 | mm | 0.0505 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.75 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 35.64 | mm | 0.143 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.1 deg, position 2 | 11.15 | mm | 0.223 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 100.96 | mm | 0.404 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.165 deg, position 3 | 11.15 | mm | 0.223 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
