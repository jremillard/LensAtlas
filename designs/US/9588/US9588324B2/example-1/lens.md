# Zoom lens, 13 elements, 12.4 to 35.71 mm, f/1.8 to 2.42

- lens: US9588324B2/example-1
- source: US9588324B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.4 to 35.71
- f_number: 1.8 to 2.42
- half_field_deg: 45.89 to 16.84
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 9 aspheric surfaces. The focal length is 12.4 to 35.71 mm at f/1.8 to
2.42, with a half field of 45.89 to 16.84 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d8 | d10 | d18 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.4 | 1.8 | 45.89 | 0.5 | 3.68 | 8.89 | 2.78 | 0.5 |
| 2 | 21.04 | 2.2 | 27.32 | 9.28 | 3.93 | 4.25 | 1.83 | 6.39 |
| 3 | 35.71 | 2.42 | 16.845 | 13.03 | 3.5 | 0.85 | 0.5 | 17.35 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.936 | 1.2 | 1.92286 / 20.88 | element 1 |
| 2 | 28.039 | 6.83 | 1.72916 / 54.68 | element 2 |
| 3 | 416.387 | d3 | air |  |
| 4 | 103.154 | 0.7 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 12.147 | 5.28 | air | asphere |
| 6 | -372.319 | 0.7 | 1.85135 / 40.1 | element 4 |
| 7 | 18.297 | 3.32 | 1.94595 / 17.98 | element 5 |
| 8 | -135.983 | d8 | air |  |
| 9 | -17.049 | 0.7 | 1.85135 / 40.1 | element 6, asphere |
| 10 | -36.725 | d10 | air |  |
| 11 | infinity | 1.2 | air | stop |
| 12 | 18.374 | 6.96 | 1.7432 / 49.34 | element 7, asphere |
| 13 | -40.462 | 1.04 | air | asphere |
| 14 | 39.991 | 5.58 | 1.58313 / 59.38 | element 8 |
| 15 | -16.954 | 0.7 | 1.92286 / 20.88 | element 9 |
| 16 | 59.097 | 0.5 | air |  |
| 17 | 35.19 | 6.43 | 1.53071 / 55.69 | element 10, asphere |
| 18 | -15.49 | d18 | air | asphere |
| 19 | -43.491 | 3.26 | 1.92286 / 20.88 | element 11 |
| 20 | -21.422 | 0.5 | air |  |
| 21 | -56.071 | 1.7 | 1.53071 / 55.69 | element 12, asphere |
| 22 | 34.52 | 5.37 | air |  |
| 23 | -11.837 | 0.8 | 1.85135 / 40.1 | element 13 |
| 24 | -22.533 | d24 | air | asphere |
| 25 | infinity | 4 | 1.51633 / 64.14 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 5.6183E-06 | -2.06924E-09 | -8.96929E-11 |
| 5 | 0 | -1.49512E-06 | 1.06534E-07 | 0 |
| 9 | 0 | 1.5278E-05 | -1.89724E-08 | 0 |
| 12 | 0 | -1.91727E-05 | 3.66676E-08 | -4.14216E-11 |
| 13 | 0 | 2.03841E-05 | -1.51783E-08 | 0 |
| 17 | 0 | -5.43835E-05 | 8.83477E-08 | 0 |
| 18 | 0 | 1.3573E-04 | -1.15736E-07 | 3.12077E-09 |
| 21 | 0 | 5.41223E-05 | 7.46065E-08 | 0 |
| 24 | 0 | -1.75556E-05 | 1.53689E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.89 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 21.04 | mm | 0.0842 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 35.71 | mm | 0.143 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
