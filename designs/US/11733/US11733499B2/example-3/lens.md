# Camera lens, 16 elements, 34 mm, f/1.83

- lens: US11733499B2/example-3
- source: US11733499B2
- example: Example 3, in text.md
- type: camera lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 34
- f_number: 1.83
- half_field_deg: 32.3
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by NIKON CORPORATION from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 16 elements and four aspheric surfaces. The focal length
is 34 mm at f/1.83, with a half field of 32.3 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.3 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | D8 | D12 | D20 | D22 | D32 |
|---|---|---|---|---|---|---|---|
| 1 | infinity | 34 | 9.608 | 1 | 1 | 4.541 | 1 |
| 2 | 175.03 | not given | 1 | 9.608 | 4.541 | 1 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.26923 | 1.8 | 1.61272 / 58.5 | element 1 |
| 2 | 21.43928 | 15.946 | air |  |
| 3 | -27.92891 | 1.8 | 1.72825 / 28.4 | element 2 |
| 4 | 140.89907 | 2.034 | air |  |
| 5 | -202.15932 | 4.983 | 1.95375 / 32.3 | element 3 |
| 6 | -45.11074 | 0.2 | air |  |
| 7 | 808.08718 | 7.245 | 1.77250 / 49.6 | element 4 |
| 8 | -40.13154 | D8 | air |  |
| 9 | -44.2522 | 1.8 | 1.84666 / 23.8 | element 5 |
| 10 | -64.16132 | 0.2 | air |  |
| 11 | 51.93777 | 6.937 | 1.49782 / 82.6 | element 6 |
| 12 | -68.38815 | D12 | air |  |
| 13 | -90.28877 | 3.4 | 1.49782 / 82.6 | element 7 |
| 14 | -42.0328 | 0.2 | air |  |
| 15 | -71.85728 | 1.8 | 1.77250 / 49.6 | element 8 |
| 16 | 988.62643 | 1.59 | air |  |
| 17 | infinity | 3.662 | air | stop |
| 18 | -37.29234 | 1.8 | 1.69343 / 53.3 | element 9, asphere |
| 19 | 38.49299 | 2.412 | 1.94594 / 18.0 | element 10 |
| 20 | 69.10901 | D20 | air |  |
| 21 | 51.49005 | 4.413 | 1.49710 / 81.5 | element 11 |
| 22 | -123.19174 | D22 | air | asphere |
| 23 | 22.03371 | 7.573 | 1.49782 / 82.6 | element 12 |
| 24 | -1063.1304 | 0.2 | air |  |
| 25 | 64.40483 | 4.966 | 1.74310 / 49.4 | element 13, asphere |
| 26 | -38.93018 | 1.8 | 1.80000 / 29.8 | element 14 |
| 27 | 231.25275 | 13.146 | air |  |
| 28 | -17.57107 | 1.8 | 1.84666 / 23.8 | element 15 |
| 29 | -44.05394 | 1.8 | 1.59201 / 67.0 | element 16 |
| 30 | -26.89621 | 12.76 | air | asphere |
| 31 | infinity | 1.6 | 1.51680 / 64.1 | plate |
| 32 | infinity | D32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | 8.88687E-06 | -4.33532E-09 | -7.68001E-11 | 2.47627E-13 |
| 22 | 0 | 5.79541E-07 | 1.75128E-09 | -6.35598E-11 | 2.31873E-13 |
| 25 | 0 | -1.22979E-05 | 7.3219E-09 | 6.68548E-12 | 4.98302E-14 |
| 30 | 0 | 1.67822E-05 | 3.01627E-08 | 1.09895E-10 | 8.41007E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34 | mm | 0.05 | printed | table 3 in text.md |
| m_2 | magnification | position 2 | -0.1768 |  | 0.001 | printed | table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the conic constant for a formula with kappa in place of 1 + K. Here K is the
  printed number minus 1.
- Rays were traced with all terms at the printed place of the image: at full opening the blur on the
  axis is 2.6 micrometers, refocused by at most 0.05 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
