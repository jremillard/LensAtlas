# Zoom lens, 21 elements, 15.45 to 58.2 mm, f/2.9

- lens: US12535664B2/example-5
- source: US12535664B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.45 to 58.2
- f_number: 2.9
- half_field_deg: 41.5 to 13.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus, and image
pickup system". It has 21 elements and 3 aspheric surfaces. The focal length is 15.45 to 58.2 mm at
f/2.9, with a half field of 41.5 to 13.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d16 | d25 | d30 | d35 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.45 | 2.9 | 41.5 | 0.8 | 28.06 | 14.4 | 2.47 | 2.46 |
| 2 | 29.99 | 2.9 | 24.4 | 12.6 | 16.26 | 3.69 | 1.67 | 13.97 |
| 3 | 58.2 | 2.9 | 13.2 | 26.36 | 2.5 | 0.79 | 6.03 | 12.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -389.691 | 1.4 | 1.90366 / 31.3 | element 1 |
| 2 | 82.287 | 1.23 | air |  |
| 3 | 110.994 | 6.05 | 1.6516 / 58.5 | element 2 |
| 4 | -281.308 | 0.15 | air |  |
| 5 | 85.673 | 4.31 | 1.6516 / 58.5 | element 3 |
| 6 | 806.235 | 0.15 | air |  |
| 7 | 54.903 | 5.58 | 1.6516 / 58.5 | element 4 |
| 8 | 785.992 | d8 | air |  |
| 9 | 276.074 | 0.9 | 1.883 / 40.8 | element 5 |
| 10 | 20.141 | 4.07 | air |  |
| 11 | -100.883 | 0.8 | 1.53775 / 74.7 | element 6 |
| 12 | 49.869 | 3.05 | air |  |
| 13 | -28.69 | 0.8 | 1.497 / 81.5 | element 7 |
| 14 | 73.099 | 3.05 | air |  |
| 15 | 69.513 | 2.56 | 1.7888 / 28.4 | element 8 |
| 16 | -73.855 | d16 | air |  |
| 17 | infinity | 1 | air | stop |
| 18 | 66.752 | 2.49 | 1.84666 / 23.8 | element 9 |
| 19 | -170.746 | 0.6 | air |  |
| 20 | 52.894 | 1 | 1.90043 / 37.4 | element 10 |
| 21 | 29.273 | 4.92 | 1.497 / 81.5 | element 11 |
| 22 | -70.437 | 2.67 | air |  |
| 23 | -36.877 | 0.05 | 1.59022 / 30.1 | element 12, asphere |
| 24 | -37.75 | 0.8 | 2.001 / 29.1 | element 13 |
| 25 | -159.049 | d25 | air |  |
| 26 | 18.192 | 6.9 | 1.497 / 81.5 | element 14 |
| 27 | -122.358 | 1.85 | air |  |
| 28 | 34.893 | 2 | 1.854 / 40.4 | element 15, asphere |
| 29 | 12.704 | 8.7 | 1.53775 / 74.7 | element 16 |
| 30 | -41.343 | d30 | air |  |
| 31 | 201.365 | 0.8 | 1.6968 / 55.5 | element 17 |
| 32 | 16.529 | 3.19 | air |  |
| 33 | 33.474 | 0.05 | 1.59022 / 30.1 | element 18, asphere |
| 34 | 29.97 | 2.61 | 1.69895 / 30.1 | element 19 |
| 35 | 91.279 | d35 | air |  |
| 36 | -7374.962 | 0.99 | 1.84666 / 23.8 | element 20 |
| 37 | 18.843 | 8 | 1.95375 / 32.3 | element 21 |
| 38 | -532.203 | 13.62 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | 0 | 2.8942E-06 | -1.34568E-08 | 6.36985E-11 | 0 |
| 28 | 0 | -2.64372E-05 | -4.41245E-08 | -1.20269E-10 | 0 |
| 33 | 0 | 9.94261E-06 | 5.3436E-08 | 4.64696E-10 | -1.17368E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.45 | mm | 0.0618 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.62 | mm | 0.0545 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 29.99 | mm | 0.12 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.62 | mm | 0.0545 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 58.2 | mm | 0.233 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 13.62 | mm | 0.0545 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
