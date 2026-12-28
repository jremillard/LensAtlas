# Zoom lens, 6 elements, 3.71 to 17.47 mm, f/2.84 to 6.08

- lens: US7952811B2/embodiment-1
- source: US7952811B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.71 to 17.47
- f_number: 2.84 to 6.08
- half_field_deg: 47.82 to 12.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup device". It has 6
elements and 8 aspheric surfaces. The focal length is 3.71 to 17.47 mm at f/2.84 to 6.08, with a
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
| 1 | 3.71 | 2.84 | 47.82 | 15.085 | 3.035 | 2.49 |
| 2 | 7.95 | 4.09 | 26.11 | 5.7 | 8.621 | 2.394 |
| 3 | 17.47 | 6.08 | 12.58 | 1.3 | 20.568 | 1.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.176 | 1.1 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 6.371 | 1.591 | air | asphere |
| 3 | 7.316 | 1.812 | 2.0017 / 20.6 | element 2, asphere |
| 4 | 13.417 | d4 | air | asphere |
| 5 | infinity | 0.5 | air | stop |
| 6 | 5.619 | 1.934 | 1.62263 / 58.2 | element 3, asphere |
| 7 | -9.097 | 0.166 | air | asphere |
| 8 | 9.907 | 1.2 | 1.83481 / 42.7 | element 4 |
| 9 | -22.955 | 0.4 | 1.72825 / 28.3 | element 5 |
| 10 | 3.365 | d10 | air |  |
| 11 | 72.285 | 1.809 | 1.6935 / 53.2 | element 6, asphere |
| 12 | -11.429 | d12 | air | asphere |
| 13 | infinity | 0.3 | 1.51872 / 64.2 |  |
| 14 | infinity | 0.72 | air |  |
| 15 | infinity | 0.5 | 1.51872 / 64.2 |  |
| 16 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.30795E-03 | -2.74563E-05 | 2.83298E-07 | -1.27146E-09 |
| 2 | 0 | -4.02309E-04 | 9.7618E-05 | -2.97293E-06 | 1.46066E-08 |
| 3 | 0 | -1.44319E-03 | 5.76486E-05 | -1.55041E-06 | 1.95053E-08 |
| 4 | 0 | -7.41809E-04 | 2.34737E-05 | -7.37123E-07 | 1.41276E-08 |
| 6 | -2.57694 | -7.01226E-04 | -2.32219E-04 | -6.79299E-07 | -4.17015E-06 |
| 7 | 4.18532 | -3.76244E-04 | -1.41281E-04 | -1.88899E-05 | -1.03773E-07 |
| 11 | 0 | 6.20887E-04 | -5.12367E-05 | 2.76052E-06 | -6.57107E-08 |
| 12 | 0 | 1.35562E-03 | -8.32716E-05 | 3.75398E-06 | -7.77118E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.71 | mm | 0.0148 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 7.95 | mm | 0.0318 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 17.47 | mm | 0.0699 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
