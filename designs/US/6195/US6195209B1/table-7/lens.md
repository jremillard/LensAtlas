# Projection lens with small lateral color for a small panel, 33.5-61.6 mm, F/3, table 7

- lens: US6195209B1/table-7
- source: US6195209B1
- example: Table 7, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 3
- object: finite
- focal_length_mm: see the table
- f_number: see the table
- magnification: see the table
- object_field_mm: 5086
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
- Field: object heights up to 2543. The largest one of each position is in the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | s5 | d6 | d19 | d26 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 33.515 | 3 | -0.008 | 4111 | 2543 | 28.303 | 33.72 | 67.439 | 24.78 | 0.542 |
| 2 | 45.013 | 3 | -0.008 | 5555 | 2500 | 33.263 | 16.96 | 33.926 | 44.123 | 0.524 |
| 3 | 61.577 | 3 | -0.008 | 7635.4 | 2500 | 40.609 | 3.82 | 7.647 | 72.1 | 0.497 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 175.6293 | 8 | 1.49/57.3 | asphere |
| 2 | 49.667 | 109.5036 | air | asphere |
| 3 | -52.236 | 3.4 | FCD1 |  |
| 4 | 140.9472 | 6 | FDS90 |  |
| 5 | 3357.669 | d6 | air |  |
| 6 | 183.0864 | 4 | S-LAL9 |  |
| 7 | 44.5967 | 13 | S-TIH10 |  |
| 8 | -92.8846 | 0.1 | air |  |
| 9 | 140.565 | 10 | FCD1 |  |
| 10 | -62.0392 | 4.2 | FD4 |  |
| 11 | 827.4523 | 5.99376 | air |  |
| 12 | -59.2354 | 4.1 | FD4 |  |
| 13 | 134.9261 | 11.2 | S-FPL52 |  |
| 14 | -74.3776 | 14.32146 | air |  |
| 15 | 292.223 | 13 | S-FPL52 |  |
| 16 | -85.7082 | 0.23 | air |  |
| 17 | infinity | 10.7 | S-FPL52 |  |
| 18 | -91.5651 | 0.5 | air |  |
| 19 | -372.4648 | 8 | 1.49/57.3 | asphere |
| 20 | -433.2704 | d19 | air | asphere |
| 21 | infinity | 35 | BK7 |  |
| 22 | infinity | 1 | air |  |
| 23 | infinity | 67.5 | BK7 |  |
| 24 | infinity | 4 | air |  |
| 25 | infinity | 3 | ZKN7 |  |
| 26 | infinity | d26 | air |  |

Index at 587.6 nm: FCD1 1.49700, FDS90 1.84666, S-LAL9 1.69100, S-TIH10 1.72825, FD4 1.75520,
S-FPL52 1.45600, BK7 1.51680, ZKN7 1.50847.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.5693E-07 | 1.6484E-10 | -5.1517E-14 | 1.8104E-18 | 2.723E-21 | -4.1156E-25 |
| 2 | -0.74 | -2.1755E-07 | -1.4824E-10 | 4.9982E-13 | -4.8115E-16 | 1.9448E-19 | -2.8216E-23 |
| 19 | 30 | -3.9107E-07 | 3.4985E-11 | -1.1275E-13 | 1.8514E-16 | -1.1746E-19 | 1.726E-23 |
| 20 | 0 | -7.8363E-09 | -5.8343E-11 | 2.1161E-13 | -2.1799E-16 | 1.2824E-19 | -4.2405E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 33.515 | mm | 0.134 | printed | table |
| magnification_1 | magnification | position 1 | -0.008 |  | 6e-05 | printed | table |
| f_2 | focal length | position 2 | 45.013 | mm | 0.18 | printed | table |
| magnification_2 | magnification | position 2 | -0.008 |  | 6e-05 | printed | table |
| f_3 | focal length | position 3 | 61.577 | mm | 0.246 | printed | table |
| magnification_3 | magnification | position 3 | -0.008 |  | 6e-05 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. All numbers are printed by the patent: distance and height of the
  object, the size of the stop and the distance of the picture.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The patent prints the shift between the two, and it follows from the table
  within 0.00 mm.
- The index of each named glass was checked with the powers of the single lenses that the patent
  prints. The conic constants, aspheric terms and stop were checked with rays on the axis and at the
  edge of the picture.
- Asphere of surface 1: the last digit of A12 cannot be read in the text (2.723?E-21). It has no
  effect.
- The table was read by an AI from the text of the patent and traced before it was taken.
