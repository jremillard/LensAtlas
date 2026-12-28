# Zoom lens, 17 elements, 72.13 to 194.06 mm, f/2.89 to 2.91

- lens: US11448862B2/embodiment-3
- source: US11448862B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.13 to 194.06
- f_number: 2.89 to 2.91
- half_field_deg: 16.7 to 6.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and imaging apparatus including the
same". It has 17 elements and 2 aspheric surfaces. The focal length is 72.13 to 194.06 mm at f/2.89
to 2.91, with a half field of 16.7 to 6.36 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d17 | d25 | d27 | d31 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 72.13 | 2.89 | 16.7 | 1.5 | 10.41 | 9.57 | 9.69 | 13.8 | 17.06 | 15.86 |
| 2 | 100 | 2.89 | 12.21 | 26.97 | 9.24 | 12.46 | 6.8 | 10.49 | 16.73 | 20.68 |
| 3 | 194.06 | 2.91 | 6.36 | 59.94 | 2.9 | 18.11 | 1.15 | 1.21 | 21.22 | 31.81 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.618 | 7.7 | 1.497 / 81.5 | element 1 |
| 2 | 581.439 | 0.2 | air |  |
| 3 | 107.681 | 2.4 | 1.6134 / 44.3 | element 2 |
| 4 | 51.46 | 12.7 | 1.43875 / 94.7 | element 3 |
| 5 | infinity | d5 | air |  |
| 6 | infinity | 3.67 | air |  |
| 7 | -617.95 | 1.45 | 1.59282 / 68.6 | element 4 |
| 8 | 66.515 | 3.79 | air |  |
| 9 | -81.698 | 1.3 | 1.76385 / 48.5 | element 5 |
| 10 | 42.75 | 4.4 | 1.85478 / 24.8 | element 6 |
| 11 | 285.171 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 52.335 | 7.05 | 1.497 / 81.5 | element 7, asphere |
| 14 | -87.607 | d14 | air |  |
| 15 | -34.35 | 1.2 | 1.5927 / 35.3 | element 8 |
| 16 | 51.821 | 5 | 1.72825 / 28.5 | element 9 |
| 17 | -93.944 | d17 | air |  |
| 18 | 126.864 | 1.35 | 2.0509 / 26.9 | element 10 |
| 19 | 45.374 | 6.25 | 1.497 / 81.5 | element 11 |
| 20 | -64.472 | 0.15 | air |  |
| 21 | 114.577 | 5.8 | 1.497 / 81.5 | element 12 |
| 22 | -44.904 | 1.35 | 2.0509 / 26.9 | element 13 |
| 23 | -77.708 | 0.15 | air |  |
| 24 | 61.735 | 4.45 | 1.90043 / 37.4 | element 14 |
| 25 | -412.192 | d25 | air |  |
| 26 | 159.922 | 1.2 | 1.618 / 63.4 | element 15 |
| 27 | 27.965 | d27 | air |  |
| 28 | -113.431 | 3.2 | 1.85478 / 24.8 | element 16 |
| 29 | -46.333 | 6.54 | air |  |
| 30 | -23.301 | 1.9 | 1.58313 / 59.4 | element 17, asphere |
| 31 | -70.381 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 13 | 0 | -1.09244E-06 | 1.04634E-09 | 2.02132E-13 | 0 | 0 |
| 30 | 0 | 1.0914E-05 | 1.43304E-08 | -2.5459E-11 | 1.38882E-13 | -1.1676E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.13 | mm | 0.289 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.7 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.21 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 194.06 | mm | 0.776 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.36 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
