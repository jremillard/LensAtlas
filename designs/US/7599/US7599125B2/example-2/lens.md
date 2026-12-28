# Zoom lens, 11 elements, 5.09 to 17.66 mm, f/2.86 to 5.2

- lens: US7599125B2/example-2
- source: US7599125B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.09 to 17.66
- f_number: 2.86 to 5.2
- half_field_deg: 41.47 to 11.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus having wide angle zoom
lens system". It has 11 elements and 7 aspheric surfaces. The focal length is 5.09 to 17.66 mm at
f/2.86 to 5.2, with a half field of 41.47 to 11.99 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d12 | d13 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.09 | 2.86 | 41.47 | 0.6 | 8.98 | 7.47 | 2.91 | 2.82 |
| 2 | 9.48 | 3.54 | 21.345 | 6 | 3.56 | 5.18 | 5.23 | 2.8 |
| 3 | 17.66 | 5.2 | 11.995 | 9.01 | 0.6 | 1 | 9.61 | 2.56 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.925 | 0.5 | 2.00069 / 25.46 | element 1 |
| 2 | 9.3 | 2.4 | air |  |
| 3 | infinity | 8.2 | 1.90366 / 31.31 |  |
| 4 | infinity | 1 | 1.90366 / 31.31 | element 2 |
| 5 | -277.51 | 0.15 | air |  |
| 6 | 26.733 | 2.4 | 1.77377 / 47.17 | element 3, asphere |
| 7 | -14.521 | d7 | air | asphere |
| 8 | -11.71 | 0.8 | 1.83481 / 42.71 | element 4, asphere |
| 9 | 36.351 | 0.35 | air | asphere |
| 10 | 180.299 | 1.9 | 1.92286 / 20.88 | element 5 |
| 11 | -14.153 | 0.6 | 1.883 / 40.76 | element 6 |
| 12 | -225.703 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 8.244 | 2.83 | 1.497 / 81.54 | element 7, asphere |
| 15 | -13.762 | 0.15 | air | asphere |
| 16 | 46.334 | 2.69 | 1.497 / 81.54 | element 8 |
| 17 | -13.419 | 0.15 | air |  |
| 18 | 9.128 | 2.98 | 1.497 / 81.54 | element 9 |
| 19 | -27.839 | 0.55 | 2.00069 / 25.46 | element 10 |
| 20 | 4.439 | d20 | air |  |
| 21 | 27.202 | 1.7 | 1.80486 / 24.73 | element 11 |
| 22 | -26.164 | d22 | air | asphere |
| 23 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -5.89429E-05 | 9.66816E-07 | 5.12267E-09 | -3.89395E-14 |
| 7 | 0 | -2.04092E-05 | 8.7699E-07 | 1.84486E-08 | -3.23636E-10 |
| 8 | 0 | 5.75214E-04 | -3.12455E-05 | 1.54493E-06 | -3.04544E-08 |
| 9 | 0 | 4.49623E-04 | -3.71061E-05 | 2.28224E-06 | -5.38299E-08 |
| 14 | 0 | -8.38654E-04 | -1.48378E-09 | -1.51482E-06 | -4.12714E-08 |
| 15 | 0 | -1.67551E-04 | 1.12879E-05 | -2.65748E-06 | 2.14781E-08 |
| 22 | 0 | -2.17795E-04 | 8.27428E-06 | -2.32055E-07 | 2.99343E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.09 | mm | 0.0204 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.96 | mm | 0.0158 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.47 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 9.48 | mm | 0.0379 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.94 | mm | 0.0158 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 17.66 | mm | 0.0706 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.15 | mm | 0.0166 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `bf_1` (calculated 4.32843), `bf_2` (calculated 4.31222), `bf_3` (calculated
  4.05266): the BF lines of Examples 1 and 2 are swapped; Example 2's spacings give 4.34, 4.33,
  4.08.
