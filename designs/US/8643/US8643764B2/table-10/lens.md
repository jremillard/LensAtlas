# Zoom lens, 10 elements, 6.06 to 23.5 mm, f/1.85 to 3.74

- lens: US8643764B2/table-10
- source: US8643764B2
- example: Table 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.06 to 23.5
- f_number: 1.85 to 3.74
- half_field_deg: 39.64 to 10.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus using zoom lens". It
has 10 elements and 6 aspheric surfaces. The focal length is 6.06 to 23.5 mm at f/1.85 to 3.74, with
a half field of 39.64 to 10.99 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d15 | d18 |
|---|---|---|---|---|---|---|
| 1 | 6.06 | 1.85 | 39.64 | 32.32 | 5.35 | 3.51 |
| 2 | 11.9 | 2.39 | 21.58 | 10.98 | 12.41 | 5.01 |
| 3 | 23.5 | 3.74 | 10.995 | 2.33 | 32.21 | 3.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -282.325 | 1.2 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 10.755 | 5.86 | air | asphere |
| 3 | 22.023 | 1.97 | 1.94595 / 17.98 | element 2 |
| 4 | 43.142 | d4 | air |  |
| 5 | infinity | 0.34 | air | stop |
| 6 | 25.472 | 1.94 | 1.7432 / 49.34 | element 3, asphere |
| 7 | -61.633 | 0.1 | air | asphere |
| 8 | 8.004 | 2.6 | 1.816 / 46.62 | element 4 |
| 9 | 13.838 | 0.72 | 1.76182 / 26.52 | element 5 |
| 10 | 6.145 | 2.1 | air |  |
| 11 | -100 | 0.7 | 1.69895 / 30.13 | element 6 |
| 12 | 13.741 | 2.5 | 1.51633 / 64.14 | element 7 |
| 13 | -17.837 | 0.5 | air | asphere |
| 14 | infinity | 0.07 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | 28.33 | 2.9 | 1.72916 / 54.68 | element 8 |
| 17 | -18.314 | 0.7 | 1.7552 / 27.51 | element 9 |
| 18 | -77.317 | d18 | air |  |
| 19 | 25.78 | 1.5 | 1.58313 / 59.38 | element 10, asphere |
| 20 | 69.992 | 2.82 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.30751E-05 | -4.90264E-07 | 2.49616E-09 | -5.98519E-12 |
| 2 | -0.866 | 6.88861E-05 | -1.04386E-07 | 0 | 0 |
| 6 | -3.859 | -2.73265E-05 | -1.72763E-06 | 0 | 0 |
| 7 | 0 | -2.68318E-05 | -1.58231E-06 | 0 | 0 |
| 13 | 0 | 3.5192E-05 | 6.27719E-07 | 0 | 0 |
| 19 | 0 | -6.43919E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.06 | mm | 0.0242 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 11.9 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 23.5 | mm | 0.094 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
