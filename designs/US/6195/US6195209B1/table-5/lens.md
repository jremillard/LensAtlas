# Projection lens with small lateral color for a small panel, 51.4-73.9 mm, F/2.81, table 5

- lens: US6195209B1/table-5
- source: US6195209B1
- example: Table 5, in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 3
- object: finite
- focal_length_mm: see the table
- f_number: see the table
- magnification: see the table
- object_field_mm: 3000
- wavelength_um: 0.5876
- reading: AI

## Description

A wide lens for projecting a small panel (liquid crystal or micromirrors) through a thick prism. The
light at the panel is telecentric. Glasses of unusual dispersion make the pictures of all colors
equally large. By U.S. Precision Lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are given by name, or as index / Abbe number. The index is that at the d line (587.6
  nm), see below the table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: behind surface 5, at the distance s5 in the table, as printed in the patent.
- Aperture: see the table.
- Field: object heights up to 1500. The largest one of each position is in the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | s5 | d6 | d19 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 51.351 | 2.81 | -0.022 | 2265.8 | 1500 | 39.84 | 39.31 | 78.612 | 26.342 | 19.043 | 0.453 |
| 2 | 61.203 | 2.81 | -0.022 | 2722.6 | 1400 | 43.74 | 20.44 | 40.873 | 26.342 | 30.135 | 0.432 |
| 3 | 73.896 | 2.81 | -0.022 | 3311 | 1400 | 48.851 | 3.54 | 7.086 | 26.342 | 44.452 | 0.409 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 316.4987 | 9 | 1.49/57.3 | asphere |
| 2 | 48.5107 | 79.22 | air | asphere |
| 3 | -68.2336 | 4.1 | FCD1 |  |
| 4 | 290.7899 | 7 | TAF3 |  |
| 5 | -157.0756 | d6 | air |  |
| 6 | 154.9494 | 8.14 | FD6D |  |
| 7 | 758.2655 | d19 | air |  |
| 8 | -1067.2049 | 8.92 | FCD1 |  |
| 9 | -119.5453 | 13.48 | air |  |
| 10 | -78.2658 | 6 | FDS |  |
| 11 | 158.5274 | 13.5 | FCD1 |  |
| 12 | -158.5274 | 0.1 | air |  |
| 13 | 139.1541 | 16.7 | FCD1 |  |
| 14 | -176.7399 | 35.55 | air |  |
| 15 | 112.215 | 19.3 | FCD1 |  |
| 16 | -157.8763 | 0.9 | air |  |
| 17 | -217.6579 | 8 | FEL6 |  |
| 18 | 217.6579 | 8.72 | air |  |
| 19 | -1204.793 | 9 | 1.49/57.3 | asphere |
| 20 | -266.7334 | d20 | air |  |
| 21 | infinity | 17 | air |  |
| 22 | infinity | 55 | BSC7 |  |
| 23 | infinity | 2.5 | BSC7 |  |
| 24 | infinity | d24 | air |  |

Index at 587.6 nm: FCD1 1.49700, TAF3 1.80420, FD6D 1.80518, FDS 1.67268, FEL6 1.53172, BSC7
1.51680.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.781E-08 | 3.8833E-11 | 4.3571E-15 | -1.0785E-18 | -3.9211E-22 | 6.9576E-26 |
| 2 | -1.2 | 4.3607E-07 | 1.0988E-10 | -3.6564E-14 | 2.5559E-17 | 1.2829E-20 | -7.5081E-24 |
| 19 | 0 | -7.7096E-07 | -5.1172E-11 | -2.0446E-14 | 1.5579E-17 | -2.9214E-21 | -7.1999E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.351 | mm | 0.205 | printed | table |
| magnification_1 | magnification | position 1 | -0.022 |  | 8.8e-05 | printed | table |
| f_2 | focal length | position 2 | 61.203 | mm | 0.245 | printed | table |
| magnification_2 | magnification | position 2 | -0.022 |  | 8.8e-05 | printed | table |
| f_3 | focal length | position 3 | 73.896 | mm | 0.296 | printed | table |
| magnification_3 | magnification | position 3 | -0.022 |  | 8.8e-05 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. All numbers are printed by the patent: distance and height of the
  object, the size of the stop and the distance of the picture.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The patent prints the shift between the two, and it follows from the table
  within 0.01 mm.
- The index of each named glass was checked with the powers of the single lenses that the patent
  prints. The conic constants, aspheric terms and stop were checked with rays on the axis and at the
  edge of the picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
