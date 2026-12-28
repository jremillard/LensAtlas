# Zoom lens, 6 elements, 3.71 to 17.47 mm, f/2.58 to 6.05

- lens: US7952811B2/embodiment-5
- source: US7952811B2
- example: Embodiment 5, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.71 to 17.47
- f_number: 2.58 to 6.05
- half_field_deg: 47.82 to 12.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup device". It has 6
elements and 8 aspheric surfaces. The focal length is 3.71 to 17.47 mm at f/2.58 to 6.05, with a
half field of 47.82 to 12.58 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 3.71 | 2.58 | 47.82 | 17.2 | 4.025 | 1.899 |
| 2 | 8.01 | 3.61 | 25.97 | 5.726 | 8.809 | 2.256 |
| 3 | 17.47 | 6.05 | 12.58 | 0.8 | 20.425 | 1.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -37.751 | 1.085 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 6.552 | 2.156 | air | asphere |
| 3 | 10.316 | 2.037 | 2.00178 / 19.3 | element 2, asphere |
| 4 | 20.713 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 6.007 | 2 | 1.62263 / 58.16 | element 3, asphere |
| 7 | -12.637 | 0.15 | air | asphere |
| 8 | 12.19 | 1.477 | 1.83481 / 47.2 | element 4 |
| 9 | -6.072 | 0.4 | 1.68893 / 31.2 | element 5 |
| 10 | 3.722 | d10 | air |  |
| 11 | 33.877 | 1.85 | 1.61881 / 63.9 | element 6, asphere |
| 12 | -12.155 | d12 | air | asphere |
| 13 | infinity | 0.3 | 1.51872 / 64.2 |  |
| 14 | infinity | 0.72 | air |  |
| 15 | infinity | 0.5 | 1.51872 / 64.2 |  |
| 16 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 7.28063E-04 | -1.1482E-05 | 6.32923E-08 | -9.1169E-11 |
| 2 | 0 | -3.01495E-04 | 5.97981E-05 | -1.6244E-06 | 2.67502E-09 |
| 3 | 0 | -8.24673E-04 | 3.98809E-05 | -1.06367E-06 | 1.07889E-08 |
| 4 | 0 | -5.61184E-04 | 2.16383E-05 | -7.25878E-07 | 8.31486E-09 |
| 6 | 0 | -1.42483E-03 | -6.67654E-05 | -3.5572E-06 | -2.45838E-07 |
| 7 | 0 | 3.48198E-05 | -7.4332E-05 | -2.08918E-06 | -1.23087E-07 |
| 11 | 0 | 7.08E-04 | -7.21864E-05 | 4.52026E-06 | -1.08313E-07 |
| 12 | 0 | 1.71107E-03 | -1.20107E-04 | 6.25978E-06 | -1.34675E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.71 | mm | 0.0148 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 8.01 | mm | 0.032 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 17.47 | mm | 0.0699 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
