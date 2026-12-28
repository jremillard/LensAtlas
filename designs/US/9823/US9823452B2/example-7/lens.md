# Zoom lens, 9 elements, 14.39 to 41.42 mm, f/3.6 to 5.6

- lens: US9823452B2/example-7
- source: US9823452B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.39 to 41.42
- f_number: 3.6 to 5.6
- half_field_deg: 40.47 to 15.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 9 elements and 6 aspheric surfaces. The focal length is 14.39 to 41.42 mm at f/3.6 to
5.6, with a half field of 40.47 to 15.14 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d8 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 14.39 | 3.6 | 40.465 | 6.52 | 13.45 | 5.77 | 7 |
| 2 | 24.24 | 4.5 | 25.11 | 7.89 | 5.21 | 5.21 | 16.52 |
| 3 | 41.42 | 5.6 | 15.14 | 5.11 | 1 | 4.63 | 31.67 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.778 | 1.8 | 1.741 / 52.64 | element 1 |
| 2 | 12.786 | 6.9 | air |  |
| 3 | 267.178 | 1.5 | 1.59201 / 67.02 | element 2, asphere |
| 4 | 54.001 | 1.09 | air | asphere |
| 5 | 66.351 | 2.3 | 1.92286 / 20.88 | element 3 |
| 6 | -139.338 | d6 | air |  |
| 7 | -16.3 | 1.2 | 1.883 / 40.76 | element 4 |
| 8 | -30.432 | d8 | air |  |
| 9 | 11.205 | 4.3 | 1.55332 / 71.68 | element 5, asphere |
| 10 | -28.851 | 1.51 | air | asphere |
| 11 | infinity | 1.76 | air | stop |
| 12 | 34.337 | 2.58 | 1.497 / 81.54 | element 6 |
| 13 | -10.674 | 1.53 | 1.90366 / 31.32 | element 7 |
| 14 | -246.597 | d14 | air |  |
| 15 | -73.126 | 3 | 1.84666 / 23.78 | element 8 |
| 16 | -19.812 | 3.61 | air |  |
| 17 | -7.811 | 1.5 | 1.53071 / 55.69 | element 9, asphere |
| 18 | -22.765 | d18 | air | asphere |
| 19 | infinity | 2.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -7.678E-05 | 0 | 0 |
| 4 | 0 | -1.21024E-04 | -2.4845E-08 | 0 |
| 9 | 0 | -4.84811E-05 | -6.49137E-08 | -1.58708E-09 |
| 10 | 0.225 | 4.80665E-05 | -4.37945E-08 | -1.2142E-10 |
| 17 | 0 | -8.15639E-05 | 5.45068E-07 | 5.5564E-08 |
| 18 | 0 | -1.02625E-04 | 1.20719E-06 | -1.58771E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.39 | mm | 0.0576 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.465 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 24.24 | mm | 0.097 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 41.42 | mm | 0.166 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
