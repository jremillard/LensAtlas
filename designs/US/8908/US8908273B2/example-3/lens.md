# Zoom lens, 18 elements, 16.48 to 33.95 mm, f/2.88

- lens: US8908273B2/example-3
- source: US8908273B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 33.95
- f_number: 2.88
- half_field_deg: 54 to 31.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Imaging lens, optical apparatus equipped therewith
and method for manufacturing imaging lens". It has 18 elements and 5 aspheric surfaces. The focal
length is 16.48 to 33.95 mm at f/2.88, with a half field of 54 to 31.5 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d12 | d14 | d22 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 2.884 | 54 | 26.94 | 4.95 | 3.17 | 12.5 | 38.46339 |
| 2 | 24 | 2.884 | 42 | 11.02 | 5.4 | 6.96 | 5.73 | 48.801468 |
| 3 | 33.95 | 2.884 | 31.5 | 1.61 | 5.76 | 10.01 | 0.15 | 63.798148 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.973 | 3 | 1.7669 / 46.85 | element 1, asphere |
| 2 | 14.85 | 12.6 | air | asphere |
| 3 | -119.014 | 1.55 | 1.883 / 40.76 | element 2 |
| 4 | 136.109 | 2.48 | air |  |
| 5 | -97.824 | 1.5 | 1.57965 / 55.96 | element 3 |
| 6 | 79.989 | 0.2 | 1.55389 / 38.09 | element 4 |
| 7 | 72.446 | 1 | air | asphere |
| 8 | 64.497 | 5.09 | 1.69974 / 28.3 | element 5 |
| 9 | -87.132 | d9 | air |  |
| 10 | 58.371 | 1.05 | 1.84666 / 23.78 | element 6 |
| 11 | 26.261 | 5.08 | 1.61508 / 43.13 | element 7 |
| 12 | -102.896 | d12 | air |  |
| 13 | 45.706 | 4.82 | 1.5545 / 50.9 | element 8 |
| 14 | -86.359 | d14 | air |  |
| 15 | infinity | 1.71 | air | stop |
| 16 | -104.348 | 2.45 | 1.83374 / 24.06 | element 9 |
| 17 | -35.279 | 1 | 1.87668 / 36.4 | element 10 |
| 18 | 49.535 | 4.55 | air |  |
| 19 | -28.181 | 0.8 | 1.883 / 40.76 | element 11 |
| 20 | -73.586 | 0.15 | air | asphere |
| 21 | 142.004 | 4.14 | 1.84666 / 23.78 | element 12 |
| 22 | -52.132 | d22 | air |  |
| 23 | 32.791 | 8.24 | 1.49782 / 82.51 | element 13 |
| 24 | -35.532 | 1.1 | 1.84809 / 41.65 | element 14 |
| 25 | 1291.165 | 0.05 | air |  |
| 26 | 50.902 | 6.05 | 1.49782 / 82.51 | element 15 |
| 27 | -55.654 | 0.15 | air |  |
| 28 | 48.297 | 1.1 | 1.883 / 40.76 | element 16 |
| 29 | 20.801 | 11.8 | 1.49782 / 82.51 | element 17 |
| 30 | -41.073 | 1.6 | 1.883 / 40.76 | element 18 |
| 31 | -102.841 | d31 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -3.243E-06 | 3.427E-09 | -2.701E-12 | -3.037E-15 | 3.682E-18 |
| 2 | -0.788 | 7.194E-06 | -2.832E-09 | 9.233E-11 | 0 | 0 |
| 7 | -32.468 | 9.425E-06 | -3.037E-08 | 3.487E-11 | 0 | 0 |
| 20 | -0.414 | 1.313E-07 | 9.955E-10 | -9.031E-14 | 7.838E-15 | 0 |
| 31 | 4.145 | 1.073E-05 | 8.287E-09 | -3.717E-12 | 1.076E-13 | 4.038E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.46 | mm | 0.154 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 54.0 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.8 | mm | 0.195 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 33.95 | mm | 0.136 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 63.78 | mm | 0.255 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
