# Zoom lens, 7 elements, 5.08 to 19.71 mm, f/2.71 to 6.23

- lens: US8081253B2/example-7
- source: US8081253B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.08 to 19.71
- f_number: 2.71 to 6.23
- half_field_deg: 39.18 to 10.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 7 elements and 7 aspheric surfaces. The focal length is 5.08 to 19.71 mm at
f/2.71 to 6.23, with a half field of 39.18 to 10.87 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 5.08 | 2.71 | 39.18 | 13 | 2.6 | 3.47 |
| 2 | 8.03 | 3.46 | 25.72 | 7.46 | 6.23 | 2.94 |
| 3 | 19.71 | 6.23 | 10.865 | 1.3 | 18.07 | 2.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -58.855 | 0.8 | 1.8061 / 40.92 | element 1, asphere |
| 2 | 6.277 | 2.16 | air | asphere |
| 3 | 9.471 | 1.17 | 1.92286 / 18.9 | element 2 |
| 4 | 17 | d4 | air |  |
| 5 | infinity | 0.6 | air | stop |
| 6 | 4.351 | 1.82 | 1.58313 / 59.38 | element 3, asphere |
| 7 | -20.893 | 0.1 | air | asphere |
| 8 | 7.239 | 1.49 | 1.816 / 46.62 | element 4 |
| 9 | -9.912 | 0.51 | 1.90366 / 31.31 | element 5 |
| 10 | 3.664 | d10 | air | asphere |
| 11 | -13.918 | 0.8 | 1.52542 / 55.78 | element 6, asphere |
| 12 | -14.157 | 0.1 | air |  |
| 13 | -28.285 | 1.75 | 1.52542 / 55.78 | element 7 |
| 14 | -7.381 | d14 | air | asphere |
| 15 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 4.44012E-04 | -6.81498E-06 | 5.22166E-08 |
| 2 | -1.079 | 7.59676E-04 | 3.19513E-06 | 0 |
| 6 | -1.617 | 1.55861E-03 | -3.5353E-06 | 0 |
| 7 | 0 | -8.59697E-05 | 3.53598E-05 | -1.81923E-06 |
| 10 | 0 | 2.43339E-03 | 9.59757E-05 | 3.89963E-05 |
| 11 | 0 | -4.22139E-04 | 1.92221E-05 | 0 |
| 14 | -1.578 | -1.73317E-04 | 8.80572E-06 | 7.7493E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.08 | mm | 0.0203 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.18 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 8.03 | mm | 0.0321 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 19.71 | mm | 0.0788 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih_1` (calculated 3.85021): real trace with the printed half angles gives
  image height 3.85 at all positions, against the printed IH 3.6.
