# Zoom lens, 6 elements, 3.71 to 17.47 mm, f/2.58 to 6.1

- lens: US7880974B2/embodiment-3
- source: US7880974B2
- example: Numerical Embodiment 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.71 to 17.47
- f_number: 2.58 to 6.1
- half_field_deg: 47.82 to 12.28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 6 elements
and 8 aspheric surfaces. The focal length is 3.71 to 17.47 mm at f/2.58 to 6.1, with a half field of
47.82 to 12.28 degrees. The table gives 3 positions.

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
| 1 | 3.71 | 2.58 | 47.82 | 17.3 | 3.627 | 2.001 |
| 2 | 7.99 | 3.61 | 26.01 | 5.857 | 8.362 | 2.314 |
| 3 | 17.47 | 6.1 | 12.28 | 0.897 | 19.833 | 1.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.529 | 1.05 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 7.314 | 2.15 | air | asphere |
| 3 | 8.67 | 1.7 | 2.00178 / 19.3 | element 2, asphere |
| 4 | 15.4 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 5.872 | 1.9 | 1.61881 / 63.9 | element 3, asphere |
| 7 | -9.4 | 0.283 | air | asphere |
| 8 | 10.353 | 1.2 | 1.83481 / 42.7 | element 4 |
| 9 | -18.052 | 0.4 | 1.71736 / 29.5 | element 5 |
| 10 | 3.457 | d10 | air |  |
| 11 | 28.43 | 1.85 | 1.61881 / 63.9 | element 6, asphere |
| 12 | -13.18 | d12 | air | asphere |
| 13 | infinity | 0.3 | 1.51872 / 64.2 |  |
| 14 | infinity | 0.72 | air |  |
| 15 | infinity | 0.5 | 1.51872 / 64.2 |  |
| 16 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.37791E-03 | -2.89953E-05 | 2.80757E-07 | -1.1514E-09 |
| 2 | 0 | -1.50727E-04 | 9.45084E-05 | -3.25E-06 | 2.76119E-08 |
| 3 | 0 | -1.46419E-03 | 5.68628E-05 | -1.61015E-06 | 1.8688E-08 |
| 4 | 0 | -9.4108E-04 | 2.86502E-05 | -9.85184E-07 | 1.44594E-08 |
| 6 | 0 | -2.35983E-03 | -1.99992E-04 | -1.10183E-06 | -3.74296E-06 |
| 7 | 0 | -1.09092E-03 | -1.4671E-04 | -1.80861E-05 | -3.06098E-07 |
| 11 | 0 | 1.12662E-03 | -7.58282E-05 | 3.71295E-06 | -8.08267E-08 |
| 12 | 0 | 2.2689E-03 | -1.34052E-04 | 5.66336E-06 | -1.10409E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.71 | mm | 0.0148 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 7.99 | mm | 0.032 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 17.47 | mm | 0.0699 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
