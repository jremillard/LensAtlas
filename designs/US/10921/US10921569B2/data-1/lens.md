# Zoom lens, 13 elements, 9.06 to 30.07 mm, f/1.65 to 2.47

- lens: US10921569B2/data-1
- source: US10921569B2
- example: Numerical Data 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.06 to 30.07
- f_number: 1.65 to 2.47
- half_field_deg: 35.55 to 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
13 elements and 5 aspheric surfaces. The focal length is 9.06 to 30.07 mm at f/1.65 to 2.47, with a
half field of 35.55 to 14.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d11 | d17 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.06 | 1.65 | 35.55 | 0.4 | 12.66 | 10.2 | 3.87 | 2.68 | 5.12 |
| 2 | 16.51 | 2.3 | 25.54 | 5.93 | 5.13 | 8.64 | 5.64 | 4.08 | 9.43 |
| 3 | 30.07 | 2.47 | 14.7 | 13.02 | 0.6 | 7.51 | 6.78 | 8.41 | 11.83 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.372 | 0.9 | 1.98738 / 16.4 | element 1 |
| 2 | 25.087 | 4.05 | 1.883 / 40.8 | element 2 |
| 3 | 489.577 | d3 | air |  |
| 4 | 50.816 | 0.75 | 1.85135 / 40.1 | element 3 |
| 5 | 9.801 | 4.05 | air | asphere |
| 6 | -21.209 | 0.55 | 1.883 / 40.8 | element 4 |
| 7 | 65.35 | 0.05 | air |  |
| 8 | 29.204 | 1.95 | 2.00272 / 19.3 | element 5 |
| 9 | -30.432 | 0.7 | air |  |
| 10 | -14.786 | 0.5 | 1.804 / 46.6 | element 6 |
| 11 | -170.404 | d11 | air |  |
| 12 | infinity | 0.25 | air | stop |
| 13 | 19.204 | 3 | 1.76802 / 49.2 | element 7, asphere |
| 14 | -34.229 | 0.05 | air | asphere |
| 15 | 15.697 | 2.45 | 1.7725 / 49.6 | element 8 |
| 16 | -802.587 | 0.5 | 1.85478 / 24.8 | element 9 |
| 17 | 11.886 | d17 | air |  |
| 18 | 21.899 | 2.35 | 1.59282 / 68.6 | element 10 |
| 19 | -63.849 | d19 | air |  |
| 20 | 77.84 | 1.8 | 1.55332 / 71.7 | element 11 |
| 21 | -36.781 | d21 | air | asphere |
| 22 | -53.199 | 0.55 | 1.89286 / 20.4 | element 12 |
| 23 | 54.967 | 0.05 | air |  |
| 24 | 14.199 | 1.6 | 1.76802 / 49.2 | element 13, asphere |
| 25 | 21.261 | d25 | air |  |
| 26 | infinity | 1 | 1.51633 / 64.1 |  |
| 27 | infinity | 0.88 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 2.32688E-06 | 9.59835E-08 | 3.12157E-09 |
| 13 | 0 | -2.90991E-05 | 5.05408E-08 | 0 |
| 14 | 0 | 3.07821E-05 | -4.676E-09 | 0 |
| 21 | 0 | 3.0486E-05 | 2.12116E-07 | -3.73039E-10 |
| 24 | 0 | -5.65313E-05 | 7.35204E-08 | -1.14484E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.06 | mm | 0.0362 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.66 | mm | 0.0266 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 16.51 | mm | 0.066 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 10.97 | mm | 0.0439 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 30.07 | mm | 0.12 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 13.37 | mm | 0.0535 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
