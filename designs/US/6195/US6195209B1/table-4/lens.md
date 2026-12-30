# Projection lens with small lateral color for a small panel, 31.4-59.2 mm, F/3, table 4

- lens: US6195209B1/table-4
- source: US6195209B1
- example: Table 4, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 3
- object: finite
- focal_length_mm: see the table
- f_number: see the table
- magnification: see the table
- object_field_mm: 5500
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
- Stop: behind surface 6, at the distance s6 in the table, as printed in the patent.
- Aperture: see the table.
- Field: object heights up to 2750. The largest one of each position is in the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | s6 | d6 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 31.431 | 3 | -0.007 | 4421.6 | 2750 | 27.413 | 35.4 | 70.803 | 11.8 | 0.18 |
| 2 | 43.011 | 3 | -0.007 | 6083.2 | 2750 | 28.067 | 0 | 32.487 | 29.862 | 0.385 |
| 3 | 59.208 | 3 | -0.007 | 8407.4 | 2750 | 39.814 | 2.02 | 4.037 | 55.522 | 0.366 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 152.1157 | 8 | 1.49/57.3 | asphere |
| 2 | 40.306 | 86.02596 | air | asphere |
| 3 | infinity | 11 | air |  |
| 4 | -64.0652 | 3.3 | FCD1 |  |
| 5 | 120.4233 | 5.5 | FD14 |  |
| 6 | infinity | d6 | air |  |
| 7 | 203.6135 | 3.4 | TAF3 |  |
| 8 | 33.1426 | 14 | FD14 |  |
| 9 | -106.0435 | 4.53801 | air |  |
| 10 | 278.2267 | 10.1 | FCD1 |  |
| 11 | -42.011 | 3.9 | FD4 |  |
| 12 | -613.6439 | 6.70793 | air |  |
| 13 | -86.0046 | 4.3 | FD4 |  |
| 14 | 103.4014 | 10.8 | FCD1 |  |
| 15 | -103.4014 | 5.06806 | air |  |
| 16 | 352.9613 | 14.7 | FCD1 |  |
| 17 | -54.336 | 1.15342 | air |  |
| 18 | -503.5699 | 7 | 1.49/57.3 | asphere |
| 19 | -138.3938 | d19 | air |  |
| 20 | infinity | 92 | FD10 |  |
| 21 | infinity | 1 | air |  |
| 22 | infinity | 59 | BSC7 |  |
| 23 | infinity | 3 | air |  |
| 24 | infinity | 1.5 | BSC7 |  |
| 25 | infinity | d25 | air |  |

Index at 587.6 nm: FCD1 1.49700, FD14 1.76182, TAF3 1.80420, FD4 1.75520, FD10 1.72825, BSC7
1.51680.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.846E-07 | -1.2374E-10 | 3.6056E-15 | 4.1919E-18 | 1.7563E-21 | -4.8084E-25 |
| 2 | -0.6 | 4.6739E-07 | 7.7888E-11 | -1.0406E-13 | -7.5454E-17 | 6.6142E-20 | -9.7771E-26 |
| 18 | 0 | -5.0533E-07 | 1.8921E-11 | -5.8477E-14 | -1.3273E-17 | 5.2172E-20 | -2.4737E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31.431 | mm | 0.126 | printed | table |
| magnification_1 | magnification | position 1 | -0.007 |  | 6e-05 | printed | table |
| f_2 | focal length | position 2 | 43.011 | mm | 0.172 | printed | table |
| magnification_2 | magnification | position 2 | -0.007 |  | 6e-05 | printed | table |
| f_3 | focal length | position 3 | 59.208 | mm | 0.237 | printed | table |
| magnification_3 | magnification | position 3 | -0.007 |  | 6e-05 | printed | table |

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
- The table was read by an AI from the text of the patent and traced before it was taken.
