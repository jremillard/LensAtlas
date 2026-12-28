# Zoom lens, 13 elements, 8.16 to 24.64 mm, f/4.08

- lens: US11221463B2/example-2
- source: US11221463B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.16 to 24.64
- f_number: 4.08
- half_field_deg: 57.54 to 23.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 8 aspheric surfaces. The focal length is 8.16 to 24.64 mm at f/4.08,
with a half field of 57.54 to 23.36 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d9 | d19 |
|---|---|---|---|---|---|---|
| 1 | 8.16 | 4.08 | 57.54 | 25.19 | 23.6 | 1 |
| 2 | 14.18 | 4.08 | 38.15 | 7.89 | 13.6 | 14.97 |
| 3 | 24.64 | 4.08 | 23.365 | 0.3 | 5.62 | 37.32 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.531 | 2.4 | 1.7725 / 49.6 | element 1 |
| 2 | 16.78 | 1.91 | air |  |
| 3 | 16.914 | 2.5 | 1.7432 / 49.34 | element 2, asphere |
| 4 | 10.682 | 13.53 | air | asphere |
| 5 | -27.892 | 1.8 | 1.437 / 95.1 | element 3 |
| 6 | 44.851 | 5.42 | 1.90043 / 37.37 | element 4 |
| 7 | -173.134 | d7 | air |  |
| 8 | 39.925 | 2.93 | 1.55332 / 71.68 | element 5, asphere |
| 9 | 186.546 | d9 | air | asphere |
| 10 | infinity | 1.3 | air | stop |
| 11 | 18.195 | 6.59 | 1.497 / 81.54 | element 6, asphere |
| 12 | -59.178 | 2.63 | air | asphere |
| 13 | 18.193 | 2.17 | 1.437 / 95.1 | element 7 |
| 14 | 163.829 | 1 | 1.816 / 46.62 | element 8 |
| 15 | 17.343 | 1.34 | air |  |
| 16 | 56.94 | 5.25 | 1.497 / 81.61 | element 9 |
| 17 | -11.704 | 0.9 | 1.816 / 46.62 | element 10 |
| 18 | 25.447 | 2.92 | 1.54072 / 47.23 | element 11 |
| 19 | -15.475 | d19 | air |  |
| 20 | 56.451 | 4.8 | 1.4971 / 81.56 | element 12, asphere |
| 21 | -34.288 | 1 | air | asphere |
| 22 | -39.292 | 1.5 | 2.001 / 29.13 | element 13 |
| 23 | -73.259 | 15.57 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.25658E-05 | -2.18345E-07 | 4.95599E-10 | -7.55349E-13 |
| 4 | -0.807 | -1.11768E-06 | -2.32798E-07 | 1.96365E-14 | 1.86656E-12 |
| 8 | 0 | -7.63903E-06 | 8.93104E-08 | 2.07003E-12 | 0 |
| 9 | 0 | -1.4548E-07 | 9.2358E-08 | -5.38169E-14 | 0 |
| 11 | 0 | -3.53872E-06 | 2.85781E-08 | -9.97145E-11 | 0 |
| 12 | 0 | 2.30938E-05 | -8.86219E-09 | -1.56344E-10 | 0 |
| 20 | 0 | 2.45361E-05 | 9.02847E-09 | 7.6162E-12 | 0 |
| 21 | 0 | 5.41154E-05 | -4.72043E-08 | -1.01267E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.16 | mm | 0.0326 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 57.54 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 14.18 | mm | 0.0567 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 24.64 | mm | 0.0986 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
