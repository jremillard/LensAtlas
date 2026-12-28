# Zoom lens, 19 elements, 20.14 to 259.66 mm, f/3.31 to 5.88

- lens: US9134512B2/embodiment-8
- source: US9134512B2
- example: Numerical Embodiment 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.14 to 259.66
- f_number: 3.31 to 5.88
- half_field_deg: 34.15 to 3.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 19 elements and 4 aspheric surfaces. The focal length is 20.14 to 259.66 mm at
f/3.31 to 5.88, with a half field of 34.15 to 3.01 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d24 | d31 | d34 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 20.14 | 3.31 | 34.15 | 0.4 | 29.03 | 2.01 | 8.76 | 1.71 | 35.83 |
| 2 | 62.85 | 4.63 | 12.26 | 29.18 | 13.26 | 6.77 | 4 | 3.11 | 52.43 |
| 3 | 259.66 | 5.88 | 3.01 | 58.42 | 0.89 | 9.54 | 1.23 | 0.93 | 68.74 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.222 | 1.13 | 1.7495 / 35.3 | element 1 |
| 2 | 55.688 | 7.06 | 1.497 / 81.5 | element 2 |
| 3 | -500.424 | 0.12 | air |  |
| 4 | 55.022 | 4.92 | 1.497 / 81.5 | element 3 |
| 5 | 309.513 | d5 | air |  |
| 6 | 44.933 | 1.2 | 1.7725 / 49.6 | element 4, asphere |
| 7 | 14.944 | 6.53 | air |  |
| 8 | -44.748 | 1.15 | 1.816 / 46.6 | element 5 |
| 9 | 37.931 | 0.15 | air |  |
| 10 | 26.892 | 4.33 | 1.84666 / 23.9 | element 6 |
| 11 | -51.741 | 1.59 | air |  |
| 12 | -24.658 | 1.09 | 1.7725 / 49.6 | element 7 |
| 13 | 901.405 | d13 | air |  |
| 14 | infinity | 0.82 | air | stop |
| 15 | 20.79 | 2.99 | 1.64769 / 33.8 | element 8 |
| 16 | 151.892 | 0.36 | air | asphere |
| 17 | 51.742 | 2.22 | 1.58144 / 40.8 | element 9 |
| 18 | -803.666 | 0.16 | air |  |
| 19 | 41.084 | 0.9 | 1.80518 / 25.4 | element 10 |
| 20 | 12.139 | 4.59 | 1.51633 / 64.1 | element 11 |
| 21 | 662.736 | d21 | air |  |
| 22 | -28.06 | 2.16 | 1.85026 / 32.3 | element 12, asphere |
| 23 | -15.093 | 0.91 | 1.6968 / 55.5 | element 13 |
| 24 | 92.898 | d24 | air |  |
| 25 | 115.879 | 3.87 | 1.48749 / 70.2 | element 14, asphere |
| 26 | -23.514 | 0 | air |  |
| 27 | 62.601 | 4.17 | 1.497 / 81.5 | element 15 |
| 28 | -30.923 | 1.07 | 1.84666 / 23.9 | element 16 |
| 29 | 198.855 | 0.16 | air |  |
| 30 | 46.53 | 3.89 | 1.801 / 35 | element 17 |
| 31 | -58.894 | d31 | air |  |
| 32 | -785.553 | 2.43 | 1.92286 / 18.9 | element 18 |
| 33 | -49.8 | 1.09 | 1.883 / 40.8 | element 19 |
| 34 | 36.102 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.24738E-06 | 5.98808E-09 | -5.81939E-11 | 2.17699E-13 |
| 16 | 0 | 1.23929E-05 | 1.15677E-08 | -1.10386E-11 | 0 |
| 22 | 0 | 4.02281E-06 | 3.36811E-09 | -2.74174E-10 | 2.78737E-12 |
| 25 | 0 | -2.27904E-05 | 2.16566E-08 | -3.79959E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.14 | mm | 0.0806 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 62.85 | mm | 0.251 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 259.66 | mm | 1.04 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
