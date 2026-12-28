# Zoom lens, 18 elements, 8.76 to 127.38 mm, f/2.88 to 4.63

- lens: US10120173B2/embodiment-4
- source: US10120173B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.76 to 127.38
- f_number: 2.88 to 4.63
- half_field_deg: 40.4 to 3.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 18 elements and 4 aspheric surfaces. The focal length is 8.76 to 127.38
mm at f/2.88 to 4.63, with a half field of 40.4 to 3.26 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d16 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.76 | 2.88 | 40.4 | 1 | 35.19 | 13.55 | 2.34 | 17.91 |
| 2 | 51.43 | 3.74 | 8.02 | 24.38 | 11.82 | 0.7 | 15.01 | 18.09 |
| 3 | 127.38 | 4.63 | 3.26 | 34.39 | 1.8 | 0.7 | 14.68 | 18.42 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 127.848 | 1.6 | 1.9165 / 31.6 | element 1 |
| 2 | 44.188 | 6.28 | 1.43875 / 94.9 | element 2 |
| 3 | -398.741 | 0.17 | air |  |
| 4 | 54.825 | 3.29 | 1.43875 / 94.9 | element 3 |
| 5 | 225.85 | 0.17 | air |  |
| 6 | 46.091 | 3.91 | 1.76385 / 48.5 | element 4 |
| 7 | 339.544 | d7 | air |  |
| 8 | -440.844 | 0.82 | 1.83481 / 42.7 | element 5 |
| 9 | 11.543 | 4.17 | air |  |
| 10 | 1425.898 | 0.62 | 1.58313 / 59.5 | element 6, asphere |
| 11 | 41.873 | 3.41 | air | asphere |
| 12 | -14.168 | 0.62 | 1.437 / 95.1 | element 7 |
| 13 | -165.224 | 0.17 | air |  |
| 14 | 104.12 | 1.82 | 1.92286 / 18.9 | element 8 |
| 15 | -56.837 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 16.025 | 4.18 | 1.58313 / 59.4 | element 9, asphere |
| 18 | -93.303 | 3.01 | air | asphere |
| 19 | 91.91 | 0.61 | 1.834 / 37.2 | element 10 |
| 20 | 17.277 | 1.16 | air |  |
| 21 | 35.972 | 2.6 | 1.437 / 95.1 | element 11 |
| 22 | -42.626 | 0.5 | air |  |
| 23 | 20.001 | 0.6 | 1.95375 / 32.3 | element 12 |
| 24 | 13.67 | 3.94 | 1.53775 / 74.7 | element 13 |
| 25 | -69.764 | d25 | air |  |
| 26 | -56.658 | 1.19 | 2.00069 / 25.5 | element 14 |
| 27 | -22.673 | 0.83 | 1.6968 / 55.5 | element 15 |
| 28 | 21.417 | d28 | air |  |
| 29 | 179.722 | 4.21 | 1.497 / 81.5 | element 16 |
| 30 | -18.637 | 0.76 | 2.00069 / 25.5 | element 17 |
| 31 | -36.055 | 0.17 | air |  |
| 32 | 28.209 | 4.39 | 1.53775 / 74.7 | element 18 |
| 33 | -51.301 | 11.7 | air |  |
| 34 | infinity | 2 | 1.51633 / 64.1 |  |
| 35 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 25418.9 | 8.39651E-05 | -2.31743E-06 | 1.32338E-08 |
| 11 | 10.8019 | 2.59711E-05 | -2.56179E-06 | 1.40038E-08 |
| 17 | -0.267657 | -1.11197E-05 | -1.56889E-08 | -4.86597E-11 |
| 18 | -53.4856 | 7.30667E-06 | -9.86003E-09 | 1.16698E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.76 | mm | 0.035 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 14.02 | mm | 0.0561 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.4 deg, position 1 | 6.45 | mm | 0.129 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 51.43 | mm | 0.206 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.02 | mm | 0.0561 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 127.38 | mm | 0.51 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 14.02 | mm | 0.0637 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
