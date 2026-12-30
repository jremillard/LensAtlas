# Zoom lens, 10 elements, 6.45 to 18.62 mm, f/3.5 to 5

- lens: US7453650B2/embodiment-7-lens-table-7
- source: US7453650B2
- example: Embodiment 7 lens table 7, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.45 to 18.62
- f_number: 3.5 to 5
- half_field_deg: 31.8 to 10.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom optical system and electronic imaging
apparatus having the same". It has 10 elements and 5 aspheric surfaces. The focal length is 6.45 to
18.62 mm at f/3.5 to 5, with a half field of 31.8 to 10.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.45 | 3.5 | 31.805 | 0.6 | 7.7 | 4.28 | 3.97 | 2.98 |
| 2 | 10.94 | 3.8 | 18.161 | 4.11 | 4.15 | 2.54 | 3.93 | 4.75 |
| 3 | 18.62 | 5 | 10.697 | 7.41 | 0.9 | 0.9 | 3.09 | 7.23 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -64.65 | 0.8 | 1.80518 / 25.42 | element 1 |
| 2 | 10.22 | 1.2 | air |  |
| 3 | infinity | 7 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.15 | air |  |
| 5 | 12.96 | 2.5 | 1.7432 / 49.34 | element 2, asphere |
| 6 | -13.9 | d6 | air | asphere |
| 7 | 21.63 | 0.8 | 1.79952 / 42.22 | element 3 |
| 8 | 8.619 | 1.2 | air |  |
| 9 | -9.218 | 0.8 | 1.8061 / 40.92 | element 4 |
| 10 | 6.493 | 1.8 | 1.84666 / 23.78 | element 5 |
| 11 | -169.6 | d11 | air |  |
| 12 | infinity | 0.4 | air | stop |
| 13 | 16.83 | 1.5 | 1.76802 / 49.24 | element 6, asphere |
| 14 | -189.4 | d14 | air | asphere |
| 15 | 13.76 | 2.5 | 1.7432 / 49.34 | element 7, asphere |
| 16 | -5.453 | 0.8 | 1.84666 / 23.78 | element 8 |
| 17 | -13.5 | d17 | air |  |
| 18 | 40.32 | 0.7 | 1.801 / 34.97 | element 9 |
| 19 | 5.7 | d19 | air |  |
| 20 | 7.537 | 2.3 | 1.497 / 81.54 | element 10 |
| 21 | -24967.7 | 1.2 | air |  |
| 22 | infinity | 0.88 | 1.54771 / 62.84 |  |
| 23 | infinity | 0.89 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.42787E-04 | 5.20969E-06 | -2.70467E-07 | 7.69228E-09 |
| 6 | 0 | 4.6621E-05 | 5.40371E-06 | -2.77354E-07 | 7.90983E-09 |
| 13 | 0 | 8.06284E-05 | -1.545E-04 | 2.72105E-05 | -1.72771E-06 |
| 14 | 0 | 1.67854E-04 | -1.65114E-04 | 2.81941E-05 | -1.73858E-06 |
| 15 | 0 | -1.43067E-04 | -2.86767E-05 | 4.50634E-06 | -2.10252E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.45 | mm | 0.0258 | printed | lens table of Embodiment 7 lens table 7 in text.md |
| f_2 | focal length | position 2 | 10.94 | mm | 0.0438 | printed | lens table of Embodiment 7 lens table 7 in text.md |
| f_3 | focal length | position 3 | 18.62 | mm | 0.0745 | printed | lens table of Embodiment 7 lens table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
