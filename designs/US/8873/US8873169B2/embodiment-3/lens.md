# Zoom lens, 10 elements, 5.13 to 49 mm, f/3.36 to 6.08

- lens: US8873169B2/embodiment-3
- source: US8873169B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.13 to 49
- f_number: 3.36 to 6.08
- half_field_deg: 37.52 to 4.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus using
the same". It has 10 elements and 5 aspheric surfaces. The focal length is 5.13 to 49 mm at f/3.36
to 6.08, with a half field of 37.52 to 4.42 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d7 | d14 | d16 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 3.36 | 37.52 | 1.02 | 14.77 | 1 | 1.2 | 6.87 |
| 2 | 16.66 | 4.67 | 13.19 | 10.33 | 4.95 | 3.12 | 5.26 | 8.36 |
| 3 | 49 | 6.08 | 4.42 | 18.67 | 0.95 | 4.61 | 14.64 | 2.95 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.753 | 0.8 | 1.95906 / 17.5 | element 1 |
| 2 | 15.707 | 3.1 | 1.55332 / 71.7 | element 2 |
| 3 | -160.894 | d3 | air | asphere |
| 4 | -64.14 | 0.7 | 2 / 40 | element 3, asphere |
| 5 | 4.871 | 2.5 | air | asphere |
| 6 | 9.816 | 1 | 1.95906 / 17.5 | element 4 |
| 7 | 19.152 | d7 | air |  |
| 8 | 7.197 | 1.3 | 1.58313 / 59.4 | element 5, asphere |
| 9 | -94.659 | 0.92 | air | asphere |
| 10 | infinity | 1.48 | air | stop |
| 11 | 12.242 | 0.5 | 1.92286 / 18.9 | element 6 |
| 12 | 7.287 | 0.45 | air |  |
| 13 | 198.604 | 1.4 | 1.60311 / 60.6 | element 7 |
| 14 | -8.528 | d14 | air |  |
| 15 | 295.69 | 0.5 | 1.7725 / 49.6 | element 8 |
| 16 | 17.091 | d16 | air |  |
| 17 | 10.318 | 1.6 | 1.7725 / 49.6 | element 9 |
| 18 | 60.617 | 0.5 | 1.95906 / 17.5 | element 10 |
| 19 | 22.477 | d19 | air |  |
| 20 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 21 | infinity | 0.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1228.02 | -2.19988E-05 | 5.18159E-07 | -6.21518E-09 | 3.31735E-11 |
| 4 | -60.6367 | -4.68198E-04 | 1.30669E-05 | 3.99678E-08 | -4.01391E-09 |
| 5 | -0.883708 | -2.73111E-04 | 1.75621E-06 | 6.74486E-07 | 1.04767E-08 |
| 8 | -0.230247 | 3.34672E-04 | 4.87173E-05 | 1.42402E-06 | 2.27189E-07 |
| 9 | 611.738 | 1.04239E-03 | 7.94055E-05 | -1.80702E-06 | 5.97972E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.52 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 16.66 | mm | 0.0666 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 9.79 | mm | 0.0392 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 49 | mm | 0.196 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.38 | mm | 0.0245 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
