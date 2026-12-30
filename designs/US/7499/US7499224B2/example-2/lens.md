# Zoom lens, 9 elements, 6.45 to 31.04 mm, f/3.33 to 4.44

- lens: US7499224B2/example-2
- source: US7499224B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.45 to 31.04
- f_number: 3.33 to 4.44
- half_field_deg: 31.635 to 6.885
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Bent type zoom optical system, and imager,
information processor and electronic camera apparatus incorporating the same". It has 9 elements and
5 aspheric surfaces. The focal length is 6.45 to 31.04 mm at f/3.33 to 4.44. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d6 | d10 | d15 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.45 | 3.33 | 31.635 | 0.7 | 13.23 | 12.75 | 3.92 | 9.51 |
| 2 | 14.08 | 3.7 | 14.83 | 7.92 | 6.01 | 5.38 | 11.12 | 9.64 |
| 3 | 31.04 | 4.44 | 6.885 | 13.43 | 0.5 | 0.5 | 20.46 | 5.25 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 210.412 | 1.04 | 1.84666 / 23.78 | element 1 |
| 2 | 13.741 | 2.15 | air |  |
| 3 | infinity | 11 | 1.801 / 34.97 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 18.216 | 2.73 | 1.7433 / 49.33 | element 2, asphere |
| 6 | -24.364 | d6 | air |  |
| 7 | -20.008 | 1 | 1.8061 / 40.92 | element 3 |
| 8 | 7.299 | 1.37 | air | asphere |
| 9 | 21.981 | 1.78 | 1.92286 / 20.88 | element 4 |
| 10 | -108.452 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | infinity | 9.5 | 1.834 / 37.16 |  |
| 13 | infinity | 0.17 | air |  |
| 14 | 24.558 | 1.4 | 1.80518 / 25.42 | element 5 |
| 15 | 52.623 | d15 | air |  |
| 16 | 10.137 | 4.19 | 1.497 / 81.54 | element 6, asphere |
| 17 | -27.484 | 1.79 | air | asphere |
| 18 | 13.991 | 2.32 | 1.48749 / 70.23 | element 7 |
| 19 | -91.86 | 0.66 | 1.80518 / 25.42 | element 8 |
| 20 | 7.838 | d20 | air |  |
| 21 | 27.168 | 2.51 | 1.52542 / 55.78 | element 9 |
| 22 | -21.646 | d22 | air | asphere |
| 23 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -4.97943E-05 | 8.78312E-09 | -1.52761E-09 | 1.68295E-11 |
| 8 | 0 | -5.95118E-04 | -1.34035E-06 | 8.79934E-08 | -6.98166E-09 |
| 16 | 0 | -8.93128E-05 | -1.02E-06 | 1.30104E-08 | -1.31039E-09 |
| 17 | 0 | 7.57998E-05 | 3.06543E-07 | -6.69238E-08 | 4.94863E-12 |
| 22 | 0 | 8.1879E-05 | -2.10127E-06 | 5.26978E-08 | 1.12678E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.45 | mm | 0.0258 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 14.08 | mm | 0.0563 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 31.04 | mm | 0.124 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
