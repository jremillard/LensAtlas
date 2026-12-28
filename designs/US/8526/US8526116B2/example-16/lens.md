# Zoom lens, 13 elements, 5.04 to 48.48 mm, f/3.72 to 7.08

- lens: US8526116B2/example-16
- source: US8526116B2
- example: Example 16, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.04 to 48.48
- f_number: 3.72 to 7.08
- half_field_deg: 38.99 to 4.61
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens with bent optical path and image
pickup apparatus using the same". It has 13 elements and 10 aspheric surfaces. The focal length is
5.04 to 48.48 mm at f/3.72 to 7.08, with a half field of 38.99 to 4.61 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d14 | d15 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.04 | 3.72 | 38.99 | 0.37 | 12.55 | 11.38 | 2.64 | 1.67 |
| 2 | 13.97 | 5.89 | 15.41 | 6.41 | 6.51 | 6.27 | 4.72 | 4.69 |
| 3 | 48.48 | 7.08 | 4.61 | 12.4 | 0.51 | 0.48 | 9.46 | 5.74 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -112.366 | 0.5 | 1.91082 / 35.25 | element 1 |
| 2 | 18.296 | 1.47 | air |  |
| 3 | infinity | 13 | 2.001 / 29.14 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 82.022 | 2.39 | 1.4971 / 81.56 | element 2, asphere |
| 6 | -16.273 | 0.2 | air | asphere |
| 7 | 15.352 | 1.72 | 1.55332 / 71.68 | element 3, asphere |
| 8 | 1427.365 | d8 | air | asphere |
| 9 | -250203.591 | 0.39 | 1.75501 / 51.16 | element 4, asphere |
| 10 | 8.727 | 1.62 | air | asphere |
| 11 | -9.152 | 0.39 | 1.59282 / 68.63 | element 5 |
| 12 | 26.976 | 0.2 | air |  |
| 13 | 17.142 | 1.32 | 1.92286 / 20.88 | element 6 |
| 14 | -973.07 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 6.192 | 2.79 | 1.58313 / 59.38 | element 7, asphere |
| 17 | -146.606 | 0.2 | air | asphere |
| 18 | 5.81 | 2.92 | 1.48749 / 70.23 | element 8 |
| 19 | -7.862 | 0.4 | 1.883 / 40.8 | element 9 |
| 20 | 3.212 | 2.13 | 1.497 / 81.54 | element 10 |
| 21 | -16.4 | d21 | air |  |
| 22 | 15354.346 | 1.41 | 1.76182 / 26.52 | element 11 |
| 23 | -6.166 | 0.43 | 1.8044 / 39.59 | element 12 |
| 24 | 5.92 | d24 | air |  |
| 25 | 24.669 | 2.43 | 1.53172 / 48.84 | element 13, asphere |
| 26 | -7.051 | 2.37 | air | asphere |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.5 | air |  |
| 29 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 30 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | 0 | -9.72583E-05 | -1.14815E-06 |
| 6 | 0 | -1.649E-04 | 5.12672E-10 |
| 7 | 0 | -1.63782E-05 | -1.43472E-07 |
| 8 | 0 | 8.0467E-05 | -1.85197E-06 |
| 9 | 0 | -2.17142E-04 | -9.09137E-08 |
| 10 | 0 | -1.64195E-04 | 5.14316E-06 |
| 16 | 0 | 6.59237E-05 | -4.72725E-07 |
| 17 | 0 | 3.75225E-04 | -7.37063E-06 |
| 25 | 0 | 3.50837E-04 | -1.51972E-05 |
| 26 | 0 | 7.20378E-04 | -1.46566E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.04 | mm | 0.0202 | printed | TABLE-US-00016 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.99 deg, position 1 | 3.53 | mm | 0.0706 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 13.97 | mm | 0.0559 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 48.48 | mm | 0.194 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
