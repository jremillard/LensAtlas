# Zoom lens, 9 elements, 14.27 to 41.17 mm, f/3.6 to 5.8

- lens: US9823452B2/example-8
- source: US9823452B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.27 to 41.17
- f_number: 3.6 to 5.8
- half_field_deg: 40.35 to 15.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 9 elements and 5 aspheric surfaces. The focal length is 14.27 to 41.17 mm at f/3.6 to
5.8, with a half field of 40.35 to 15.18 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d6 | d12 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 14.27 | 3.6 | 40.355 | 8 | 9.03 | 5.6 | 1.26 |
| 2 | 24.26 | 4.5 | 25.125 | 6.35 | 4.1 | 2.93 | 11.48 |
| 3 | 41.17 | 5.8 | 15.18 | 4.97 | 1 | 1 | 27.23 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.483 | 1.8 | 1.76802 / 49.24 | element 1 |
| 2 | 12.316 | 4.4 | air | asphere |
| 3 | 17.751 | 2.8 | 1.84666 / 23.78 | element 2 |
| 4 | 33.966 | d4 | air |  |
| 5 | -16.5 | 1.2 | 1.883 / 40.76 | element 3 |
| 6 | -34.698 | d6 | air |  |
| 7 | 12.895 | 2.8 | 1.72903 / 54.04 | element 4, asphere |
| 8 | -32.267 | 1.3 | air | asphere |
| 9 | infinity | 3.79 | air | stop |
| 10 | 109.18 | 1 | 2.001 / 29.13 | element 5 |
| 11 | 8.803 | 3.9 | 1.497 / 81.54 | element 6 |
| 12 | -13.725 | d12 | air |  |
| 13 | -22.021 | 1.5 | 1.51742 / 52.43 | element 7 |
| 14 | -119.884 | 1.2 | air |  |
| 15 | 121.348 | 4 | 1.84666 / 23.78 | element 8 |
| 16 | -24.716 | 3.3 | air |  |
| 17 | -11.793 | 1.5 | 1.61881 / 63.85 | element 9, asphere |
| 18 | -184.374 | d18 | air | asphere |
| 19 | infinity | 2.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -4.13906E-05 | -8.9055E-08 | -3.97702E-09 | 3.2658E-11 | -2.31006E-13 |
| 7 | 0 | -6.61462E-05 | 9.10274E-08 | 0 | 0 | 0 |
| 8 | 0.225 | 6.99593E-05 | 1.969E-08 | 0 | 0 | 0 |
| 17 | 0 | 8.84124E-05 | 7.38725E-07 | 0 | 0 | 0 |
| 18 | 0 | 2.08683E-05 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.27 | mm | 0.0571 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.355 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 24.26 | mm | 0.097 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 41.17 | mm | 0.165 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
