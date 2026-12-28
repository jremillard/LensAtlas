# Zoom lens, 17 elements, 12.36 to 98.01 mm, f/4.08

- lens: US10061106B2/example-13
- source: US10061106B2
- example: Example 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.36 to 98.01
- f_number: 4.08
- half_field_deg: 41.52 to 6.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 17 elements and 6 aspheric surfaces. The focal length is 12.36 to 98.01 mm at f/4.08,
with a half field of 41.52 to 6.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d23 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 12.36 | 4.08 | 41.515 | 0.64 | 36.16 | 2.51 | 5.52 |
| 2 | 34.63 | 4.07 | 16.865 | 22.24 | 12.06 | 10.99 | 12.4 |
| 3 | 98.01 | 4.08 | 6.05 | 53.61 | 1.3 | 19.49 | 12.55 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.654 | 2.5 | 1.85478 / 24.8 | element 1 |
| 2 | 68.972 | 7.05 | 1.497 / 81.54 | element 2 |
| 3 | infinity | 0.15 | air |  |
| 4 | 59.662 | 5.16 | 1.497 / 81.54 | element 3 |
| 5 | 174.229 | d5 | air |  |
| 6 | 162.713 | 1.65 | 1.88052 / 37.17 | element 4, asphere |
| 7 | 13.85 | 7.36 | air | asphere |
| 8 | -21.183 | 1 | 1.59282 / 68.62 | element 5 |
| 9 | 31.779 | 4.15 | 2.00069 / 25.46 | element 6 |
| 10 | -43.296 | 1.35 | air |  |
| 11 | -21.193 | 1.2 | 1.83481 / 42.73 | element 7 |
| 12 | -42.594 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 23.901 | 4.14 | 1.58253 / 59.32 | element 8, asphere |
| 15 | -406.739 | 3.84 | air | asphere |
| 16 | 48.1 | 3.7 | 1.497 / 81.54 | element 9 |
| 17 | -48.1 | 0.5 | air |  |
| 18 | 66 | 1 | 1.91082 / 35.25 | element 10 |
| 19 | 15.507 | 3.71 | 1.497 / 81.54 | element 11 |
| 20 | 50.727 | 1.2 | air |  |
| 21 | 24.523 | 0.8 | 1.85478 / 24.8 | element 12 |
| 22 | 17.859 | 5.12 | 1.58253 / 59.32 | element 13 |
| 23 | -52.522 | d23 | air | asphere |
| 24 | 134.838 | 0.9 | 1.83481 / 42.73 | element 14 |
| 25 | 11 | 3.47 | 1.80809 / 22.76 | element 15 |
| 26 | 17.5 | d26 | air |  |
| 27 | 30 | 1.2 | 2.001 / 29.13 | element 16 |
| 28 | 19.799 | 10.1 | 1.51593 / 64.25 | element 17 |
| 29 | -30.584 | 11.14 | air | asphere |
| 30 | infinity | 4 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 6 | 0 | -5.77781E-06 | 1.103E-07 | -3.78631E-10 | 4.50834E-13 | 1.02073E-15 | -1.91695E-18 |
| 7 | 0 | -2.82349E-05 | 1.10626E-07 | -3.02561E-09 | 6.48799E-11 | -6.00343E-13 | 2.12998E-15 |
| 14 | 0 | -5.77715E-06 | -6.66472E-08 | 2.81951E-10 | -2.02398E-12 | 0 | 0 |
| 15 | 0 | 1.87021E-05 | -7.22335E-08 | 2.50887E-10 | -1.96088E-12 | 0 | 0 |
| 23 | 0 | 9.56313E-06 | 4.31157E-09 | 8.43502E-12 | 0 | 0 | 0 |
| 29 | 0 | 3.70582E-06 | -9.46558E-08 | 3.92268E-10 | -1.24714E-12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.36 | mm | 0.0494 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 34.63 | mm | 0.139 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 98.01 | mm | 0.392 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
