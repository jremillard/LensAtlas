# Zoom lens, 13 elements, 12.24 to 59 mm, f/4.01 to 5.73

- lens: US8339714B2/example-1
- source: US8339714B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.24 to 59
- f_number: 4.01 to 5.73
- half_field_deg: 44.47 to 10.29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus incorporating
the same". It has 13 elements and 7 aspheric surfaces. The focal length is 12.24 to 59 mm at f/4.01
to 5.73, with a half field of 44.47 to 10.29 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d10 | d11 | d17 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.24 | 4.01 | 44.47 | 0.8 | 26.47 | 20.11 | 1.8 | 2.17 |
| 2 | 26.8 | 4.86 | 21.8 | 16.31 | 10.96 | 10.7 | 4.15 | 9.23 |
| 3 | 59 | 5.73 | 10.29 | 26.27 | 1 | 1 | 10.07 | 13.01 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.912 | 1.4 | 1.84666 / 23.78 | element 1 |
| 2 | 45.147 | 6.69 | 1.72916 / 54.68 | element 2 |
| 3 | 283.392 | d3 | air |  |
| 4 | 111.625 | 1.2 | 1.83481 / 42.71 | element 3 |
| 5 | 13.602 | 8.52 | air |  |
| 6 | -34.083 | 1.1 | 1.788 / 47.37 | element 4 |
| 7 | 28.705 | 5.46 | 1.84666 / 23.78 | element 5 |
| 8 | -132.078 | 0.1 | air |  |
| 9 | 82.32 | 2.98 | 1.52542 / 55.78 | element 6, asphere |
| 10 | -127.407 | d10 | air | asphere |
| 11 | infinity | d11 | air | stop |
| 12 | 14.782 | 4.64 | 1.497 / 81.54 | element 7, asphere |
| 13 | -58.889 | 0.1 | air | asphere |
| 14 | 16.19 | 4.52 | 1.51633 / 64.14 | element 8 |
| 15 | -71.73 | 1.35 | 1.883 / 40.76 | element 9 |
| 16 | 10.334 | 4.77 | 1.497 / 81.54 | element 10 |
| 17 | -26.51 | d17 | air | asphere |
| 18 | -589.551 | 1 | 1.804 / 46.57 | element 11 |
| 19 | 9.438 | 2.06 | 1.84666 / 23.78 | element 12 |
| 20 | 13.756 | d20 | air |  |
| 21 | 30.356 | 3.9 | 1.51633 / 64.14 | element 13, asphere |
| 22 | -70.714 | 13.4 | air | asphere |
| 23 | infinity | 4 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 4.8148E-05 | -9.50101E-08 | 3.10123E-09 | -1.06248E-11 |
| 10 | 0 | 3.1786E-05 | -5.95034E-08 | 3.20925E-09 | -1.28394E-11 |
| 12 | 0 | -2.14397E-05 | 3.59448E-07 | -7.60025E-09 | 5.16822E-11 |
| 13 | 0 | 1.62633E-05 | 4.03049E-07 | -9.70801E-09 | 6.87773E-11 |
| 17 | 0 | 6.31351E-05 | 4.29315E-07 | 1.99802E-10 | 6.12862E-11 |
| 21 | 0 | 3.73857E-05 | -2.93542E-07 | 1.94813E-09 | -1.45331E-11 |
| 22 | 0 | 3.31689E-05 | -3.17518E-07 | 1.80831E-09 | -1.49415E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.24 | mm | 0.049 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.47 deg, position 1 | 10.82 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 26.8 | mm | 0.107 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 59 | mm | 0.236 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
