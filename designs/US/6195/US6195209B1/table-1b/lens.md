# Projection lens with small lateral color for a small panel, 13.4 mm, F/3, table 1B

- lens: US6195209B1/table-1b
- source: US6195209B1
- example: Table 1b, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 1
- object: finite
- focal_length_mm: 13.423
- f_number: 3.0
- magnification: -0.0133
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

- Object at a distance of 990.865 from surface 1.
- Stop: surface 6.
- Aperture: 9.675 mm diameter at the stop.
- Field: object heights up to 762.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.609 | 3.32 | ACRYLIC | asphere |
| 2 | 11.1107 | 18.27333 | air | asphere |
| 3 | -46.8988 | 1.66 | S-FPL51 |  |
| 4 | 72.0284 | 5.395 | LAF7 |  |
| 5 | -39.0089 | 16.24558 | air |  |
| 6 | infinity | 16.96362 | air | stop |
| 7 | infinity | 7.885 | FC5 |  |
| 8 | -17.2589 | 1.66 | FD6 |  |
| 9 | -46.1508 | 0.415 | air |  |
| 10 | 67.5491 | 8.3 | BACD5 |  |
| 11 | -32.1168 | 0.415 | air |  |
| 12 | -332 | 4.98 | ACRYLIC |  |
| 13 | -43.6995 | 5.00249 | air | asphere |
| 14 | infinity | 30 | BSC7 |  |
| 15 | infinity | 2.75 | SIO2 |  |
| 16 | infinity | 4.36043 | air |  |

Index at 587.6 nm: ACRYLIC 1.49174, S-FPL51 1.49700, LAF7 1.74950, FC5 1.48749, FD6 1.80518, BACD5
1.58913, BSC7 1.51680, SIO2 1.45846.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.6176E-07 | 1.0942E-08 | -7.078E-11 | 5.5932E-14 | 1.0626E-16 | -5.0397E-20 |
| 2 | -0.87623 | 2.2483E-05 | -2.991E-08 | 1.5696E-09 | -7.5487E-12 | -1.3617E-14 | 1.0615E-16 |
| 13 | 0 | 1.5668E-05 | 2.0198E-08 | -1.4769E-10 | 6.7756E-13 | -1.4567E-15 | 1.7726E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.423 | mm | 0.0537 | printed | table |
| magnification | magnification |  | -0.0133 |  | 6e-05 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. All numbers are printed by the patent: distance and height of the
  object, the size of the stop and the distance of the picture.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The paraxial focus is 0.06 mm behind it.
- The index of each named glass was checked with the powers of the single lenses that the patent
  prints. The conic constants, aspheric terms and stop were checked with rays on the axis and at the
  edge of the picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
