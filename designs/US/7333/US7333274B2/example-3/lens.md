# Zoom lens, 8 elements, 6.077 to 17.355 mm, f/1.84 to 2.24

- lens: US7333274B2/example-3
- source: US7333274B2
- example: Example 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.077 to 17.355
- f_number: 1.84 to 2.24
- half_field_deg: 37.99 to 14.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image taking apparatus equipped with a zoom
lens system". It has 8 elements and 4 aspheric surfaces. The focal length is 6.077 to 17.355 mm at
f/1.84 to 2.24, with a half field of 37.99 to 14.23 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.077 | 1.84 | 37.99 | 1 | 14.52 | 3.75 | 3.28 |
| 2 | 10.502 | 2.05 | 23.27 | 7.48 | 5.69 | 4.43 | 5.18 |
| 3 | 17.355 | 2.24 | 14.23 | 16.09 | 1.64 | 7.16 | 6.19 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.793 | 4.8 | 1.48749 / 70.23 | element 1 |
| 2 | 172.819 | d2 | air |  |
| 3 | 28.34 | 1.3 | 1.90366 / 31.31 | element 2 |
| 4 | 7.773 | 3.48 | air |  |
| 5 | -78.545 | 1 | 1.816 / 46.62 | element 3 |
| 6 | 15.477 | 1.54 | air |  |
| 7 | 15.956 | 2.6 | 1.92286 / 18.9 | element 4 |
| 8 | 73.792 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 12.637 | 3 | 1.8061 / 40.73 | element 5, asphere |
| 11 | -33.558 | 0.3 | air | asphere |
| 12 | 9.979 | 3.3 | 1.7725 / 49.6 | element 6 |
| 13 | -102.518 | 0.9 | 1.92286 / 18.9 | element 7 |
| 14 | 5.866 | d14 | air |  |
| 15 | 12.579 | 3 | 1.81474 / 37.03 | element 8, asphere |
| 16 | -79.82 | d16 | air | asphere |
| 17 | infinity | 0.95 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.6 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 1.01 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -0.338 | -1.6776E-04 | -1.01067E-06 | -1.54472E-07 | 0 |
| 11 | -14.065 | -1.47944E-04 | -1.16748E-06 | -1.26121E-07 | 0 |
| 15 | 2.162 | -1.39058E-04 | -9.02918E-08 | 6.40694E-08 | -1.98927E-09 |
| 16 | -38.549 | 1.29933E-04 | 8.03738E-07 | 1.70648E-07 | -2.88993E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.077 | mm | 0.0243 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 10.502 | mm | 0.042 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 17.355 | mm | 0.0694 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
