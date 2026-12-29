# Zoom lens, 8 elements, 4.64 to 13.23 mm, f/2.87 to 5.6

- lens: US8098301B2/embodiment-2
- source: US8098301B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.64 to 13.23
- f_number: 2.87 to 5.6
- half_field_deg: 32.65 to 11.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 8
elements and 6 aspheric surfaces. The focal length is 4.64 to 13.23 mm at f/2.87 to 5.6, with a half
field of 32.65 to 11.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d9 | d14 |
|---|---|---|---|---|---|---|
| 1 | 4.64 | 2.87 | 32.65 | 1.35 | 8.7 | 3.7 |
| 2 | 7.83 | 3.9 | 19.35 | 3.39 | 3.59 | 6.77 |
| 3 | 13.23 | 5.6 | 11.95 | 1.35 | 0.65 | 11.74 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1300.604 | 0.55 | 1.847 / 23.8 | element 1 |
| 2 | 9.533 | 1.43 | air |  |
| 3 | infinity | 6.7 | 1.834 / 37.3 |  |
| 4 | infinity | 0.4 | air |  |
| 5 | 75.094 | 1.26 | 1.583 / 30 | element 2, asphere |
| 6 | -12.743 | d6 | air | asphere |
| 7 | -7.891 | 0.5 | 1.53 / 55.8 | element 3 |
| 8 | 6.044 | 1.34 | 1.583 / 30 | element 4 |
| 9 | 113.676 | d9 | air |  |
| 10 | 4.227 | 1.75 | 1.583 / 59.5 | element 5, asphere |
| 11 | -10.782 | 0.5 | air | asphere |
| 12 | 5.215 | 1.62 | 1.689 / 31.2 | element 6 |
| 13 | -4.444 | 0.6 | 1.847 / 23.8 | element 7 |
| 14 | 2.582 | d14 | air |  |
| 15 | -9.46 | 1.7 | 1.53 / 55.8 | element 8, asphere |
| 16 | -3.548 | 1.1 | air | asphere |
| 17 | infinity | 0.5 | 1.517 / 64.2 |  |
| 18 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -7.012E-04 | -4.62E-05 | 4.876E-06 | 0 |
| 6 | 0 | -8.232E-04 | -3.743E-05 | 5.331E-06 | -3.509E-08 |
| 10 | 0 | -1.472E-03 | 6.762E-05 | -1.869E-05 | 5.064E-07 |
| 11 | 0 | 7.856E-04 | 7.633E-05 | -2.318E-05 | 1.167E-06 |
| 15 | 0 | 2.55E-03 | 0 | 0 | 0 |
| 16 | 0 | 7.367E-03 | 3.188E-04 | -6.024E-05 | 4.537E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.64 | mm | 0.0186 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 7.83 | mm | 0.0313 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 13.23 | mm | 0.0529 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
