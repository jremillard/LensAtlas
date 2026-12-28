# Zoom lens, 12 elements, 5.55 to 53.24 mm, f/2.9 to 4.24

- lens: US7307797B2/embodiment-8
- source: US7307797B2
- example: Embodiment 8, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.55 to 53.24
- f_number: 2.9 to 4.24
- half_field_deg: 31.64 to 3.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens system, lens
barrel, imaging device and camera". It has 12 elements and 3 aspheric surfaces. The focal length is
5.55 to 53.24 mm at f/2.9 to 4.24, with a half field of 31.64 to 3.5 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d22 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.55 | 2.9 | 31.64 | 1.7776 | 19.7024 | 6.4473 | 8.4841 | 1.095868 |
| 2 | 17.24 | 4.02 | 10.63 | 10.6812 | 7.4376 | 8.8724 | 18.3238 | 1.052347 |
| 3 | 53.24 | 4.24 | 3.5 | 20.114 | 1.5 | 18 | 15.1335 | 1.101399 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.13 | 0.95 | 1.84666 / 23.78 | element 1 |
| 2 | 24.853 | 4.5 | 1.48749 / 70.45 | element 2 |
| 3 | infinity | 0.15 | air |  |
| 4 | 25.187 | 3 | 1.7725 / 49.65 | element 3 |
| 5 | 94.92 | d5 | air |  |
| 6 | 94.92 | 0.6305 | 1.83481 / 42.72 | element 4 |
| 7 | 6.014 | 3.5532 | air |  |
| 8 | infinity | 4.365 | 1.62299 / 58.17 |  |
| 9 | infinity | 4.365 | 1.62299 / 58.17 |  |
| 10 | infinity | 0.307 | air |  |
| 11 | -19.577 | 0.6984 | 1.60602 / 57.44 | element 5, asphere |
| 12 | 16.652 | 0.3012 | air |  |
| 13 | 36.72 | 1.94 | 1.84666 / 23.78 | element 6 |
| 14 | -27.011 | d14 | air |  |
| 15 | infinity | 1.746 | air | stop |
| 16 | 9.622 | 1.94 | 1.8061 / 40.73 | element 7 |
| 17 | 213.444 | 2.1637 | air |  |
| 18 | 11.396 | 1.94 | 1.66547 / 55.18 | element 8, asphere |
| 19 | -14.883 | 0.582 | 1.80518 / 25.46 | element 9 |
| 20 | 6.965 | d20 | air |  |
| 21 | 12.084 | 1.649 | 1.51443 / 63.28 | element 10, asphere |
| 22 | 27.615 | d22 | air |  |
| 23 | 13.538 | 2.231 | 1.6968 / 55.48 | element 11 |
| 24 | -13.538 | 0.582 | 1.7552 / 27.52 | element 12 |
| 25 | -31.899 | 0.8859 | air |  |
| 26 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -5.1214 | 2.1879E-04 | 2.8061E-06 | -2.6918E-08 | 1.7724E-09 |
| 18 | 0 | -2.5395E-04 | -2.6126E-06 | -1.5953E-07 | 2.6553E-09 |
| 21 | 0.24552 | -7.0577E-05 | 3.758E-07 | -2.0239E-08 | 1.7546E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.55 | mm | 0.0222 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 17.24 | mm | 0.069 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 53.24 | mm | 0.213 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
