# Zoom lens, 8 elements, 10.36 to 34.94 mm, f/2.06 to 5

- lens: US9804371B2/embodiment-5
- source: US9804371B2
- example: Embodiment 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.36 to 34.94
- f_number: 2.06 to 5
- half_field_deg: 32.44 to 12.74
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 8 elements and 5 aspheric surfaces. The focal length is 10.36 to 34.94
mm at f/2.06 to 5, with a half field of 32.44 to 12.74 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d6 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 10.36 | 2.06 | 32.44 | 16.5 | 0 | 5.86 | 5.26 |
| 2 | 14.32 | 3.56 | 28.88 | 10.58 | 0.18 | 10.95 | 4.56 |
| 3 | 34.94 | 5 | 12.74 | 1.32 | -0.03 | 32.78 | 2.73 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -43.194 | 1 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 12.779 | 2.17 | air | asphere |
| 3 | 18.922 | 1.8 | 2.00272 / 19.3 | element 2 |
| 4 | 47.661 | d4 | air |  |
| 5 | infinity | 0 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | 11.288 | 2.21 | 1.83481 / 42.7 | element 3, asphere |
| 8 | 3755.039 | 0.2 | air | asphere |
| 9 | 10.533 | 2.65 | 1.883 / 40.8 | element 4 |
| 10 | -35.004 | 0.45 | 1.85478 / 24.8 | element 5 |
| 11 | 6.066 | 1.88 | air |  |
| 12 | -43.023 | 0.45 | 1.64769 / 33.8 | element 6 |
| 13 | -70.845 | 2.1 | 1.883 / 40.8 | element 7 |
| 14 | -28.678 | 0.27 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | 95.172 | 3.23 | 1.59201 / 67 | element 8 |
| 17 | -20.729 | d17 | air | asphere |
| 18 | infinity | 1.09 | 1.51633 / 64.1 |  |
| 19 | infinity | 1.66 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -2.81207E-05 | 1.41083E-06 | -2.49004E-08 | 1.76226E-10 | -3.30667E-13 |
| 2 | -0.254449 | -6.03619E-05 | 1.07517E-06 | -4.9882E-09 | -3.58811E-10 | 4.04805E-12 |
| 7 | -0.145588 | -6.66498E-05 | -2.86358E-07 | 2.56849E-09 | 0 | 0 |
| 8 | 0 | 5.93246E-06 | 1.77846E-07 | 0 | 0 | 0 |
| 17 | 0 | 5.14238E-05 | -2.27005E-07 | -1.71006E-09 | 2.27206E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.36 | mm | 0.0414 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.64 | mm | 0.0306 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 14.32 | mm | 0.0573 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.94 | mm | 0.0278 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 34.94 | mm | 0.14 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.11 | mm | 0.0204 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
