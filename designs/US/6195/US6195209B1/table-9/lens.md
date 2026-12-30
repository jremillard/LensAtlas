# Projection lens with small lateral color for a small panel, 12.4 mm, F/5, table 9

- lens: US6195209B1/table-9
- source: US6195209B1
- example: Table 9, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 1
- object: finite
- focal_length_mm: 12.3908
- f_number: 5.0
- magnification: -0.0121
- object_field_mm: 1524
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

- Object at a distance of 1004.99 from surface 1.
- Stop: surface 6.
- Aperture: 5.194 mm diameter at the stop.
- Field: object heights up to 762.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -135.7116 | 4 | ACRYLIC | asphere |
| 2 | 12.4471 | 17.12749 | air | asphere |
| 3 | 91.5459 | 1.5 | S-LAL18 |  |
| 4 | 14.5117 | 4 | S-TIH14 |  |
| 5 | 372.2407 | 8.68741 | air |  |
| 6 | infinity | 11.2119 | air | stop |
| 7 | -61.0315 | 7 | S-FPL53 |  |
| 8 | -11.4137 | 1.8 | LAF7 |  |
| 9 | -27.4207 | 0.5 | air |  |
| 10 | 147.8397 | 5.5 | S-FPL53 |  |
| 11 | -25.0976 | 0.5 | air |  |
| 12 | -213.9106 | 5 | S-FPL53 |  |
| 13 | -29.2561 | 0.25 | air |  |
| 14 | -162.7705 | 4 | ACRYLIC |  |
| 15 | -37.7819 | 1.72992 | air | asphere |
| 16 | infinity | 25.4 | SF1 |  |
| 17 | infinity | 25.4 | BK7 |  |
| 18 | infinity | 1.35 | BK7 |  |
| 19 | infinity | -0.00262 | air |  |

Index at 587.6 nm: ACRYLIC 1.49174, S-LAL18 1.72916, S-TIH14 1.76182, S-FPL53 1.43875, LAF7 1.74950,
SF1 1.71736, BK7 1.51680.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 9.2449E-05 | -4.5052E-07 | 5.1305E-10 | 6.8379E-12 | -3.3826E-14 | 4.6808E-17 |
| 2 | -0.1644 | 6.4988E-05 | 5.0156E-07 | -1.2742E-08 | 1.8984E-12 | 1.2845E-12 | -7.6365E-15 |
| 15 | 0 | 1.5415E-05 | -2.424E-09 | 1.5005E-10 | -1.2277E-12 | 5.0941E-15 | -6.9312E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.3908 | mm | 0.0496 | printed | table |
| magnification | magnification |  | -0.0121 |  | 6e-05 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. All numbers are printed by the patent: distance and height of the
  object, the size of the stop and the distance of the picture.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The paraxial focus is 0.05 mm behind it.
- The index of each named glass was checked with the powers of the single lenses that the patent
  prints. The conic constants, aspheric terms and stop were checked with rays on the axis and at the
  edge of the picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
