# Zoom lens, 13 elements, 4.75 to 46.38 mm, f/3.46 to 4.99

- lens: US7630142B2/example-6
- source: US7630142B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.75 to 46.38
- f_number: 3.46 to 4.99
- half_field_deg: 39.73 to 4.475
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Bent type zoom optical system and imaging
system using the same". It has 13 elements and 7 aspheric surfaces. The focal length is 4.75 to
46.38 mm at f/3.46 to 4.99. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d19 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.75 | 3.46 | 39.73 | 0.51 | 13.48 | 9.18 | 1.39 | 4.63 | 6.17 |
| 2 | 14.68 | 3.99 | 13.54 | 9.56 | 4.67 | 1.25 | 5.16 | 6.67 | 8.29 |
| 3 | 46.38 | 4.99 | 4.475 | 16.39 | 0.98 | 0.95 | 9.55 | 9.63 | 1.25 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 653.204 | 1.26 | 1.84666 / 23.78 | element 1 |
| 2 | 43.561 | 3.37 | 1.48749 / 70.23 | element 2 |
| 3 | -210.296 | 0.15 | air |  |
| 4 | 18.151 | 4.62 | 1.62299 / 58.12 | element 3, asphere |
| 5 | -145.174 | d5 | air | asphere |
| 6 | -92.644 | 0.9 | 1.8061 / 40.92 | element 4 |
| 7 | 5.852 | 2.86 | air | asphere |
| 8 | -24.154 | 0.6 | 1.883 / 40.76 | element 5 |
| 9 | 16.994 | 1.95 | 1.92286 / 20.88 | element 6 |
| 10 | -712.41 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | -601.72 | 1.19 | 1.80518 / 25.42 | element 7 |
| 13 | -33.661 | 10.3 | air |  |
| 14 | infinity | d14 | air |  |
| 15 | 13.76 | 7.78 | 1.61881 / 63.85 | element 8, asphere |
| 16 | -12.95 | 0.7 | 1.90366 / 31.31 | element 9 |
| 17 | 86.12 | 0.15 | air |  |
| 18 | 16.484 | 2.85 | 1.58423 / 30.49 | element 10 |
| 19 | -28.611 | d19 | air | asphere |
| 20 | 19.36 | 2.96 | 1.48749 / 70.44 | element 11 |
| 21 | -21.122 | 0.73 | 2.00069 / 25.46 | element 12 |
| 22 | 18.596 | d22 | air |  |
| 23 | 27.717 | 2.87 | 1.52542 / 55.78 | element 13, asphere |
| 24 | -14.958 | d24 | air | asphere |
| 25 | infinity | 0.85 | 1.54771 / 62.84 |  |
| 26 | infinity | 0.5 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 5.07069E-07 | -1.07496E-07 | -2.8476E-10 | 1.57752E-12 |
| 5 | 0 | 2.50503E-05 | -2.66972E-07 | 1.18662E-09 | -1.69886E-12 |
| 7 | 0 | -4.89796E-04 | -5.38468E-06 | -2.51002E-09 | -1.67791E-08 |
| 15 | 0 | 3.2892E-05 | 1.1387E-06 | -1.30908E-08 | 1.67483E-10 |
| 19 | 0 | 1.74075E-04 | 2.01408E-06 | -3.08884E-08 | 4.92822E-10 |
| 23 | 0 | -4.08561E-04 | 1.38541E-06 | -1.4086E-07 | -3.27813E-10 |
| 24 | 0 | -2.49782E-04 | 8.61175E-07 | -1.05973E-07 | -2.81721E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.75 | mm | 0.019 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 14.68 | mm | 0.0587 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 46.38 | mm | 0.186 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
