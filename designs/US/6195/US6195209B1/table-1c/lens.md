# Projection lens with small lateral color for a small panel, 13.4 mm, F/3, table 1C

- lens: US6195209B1/table-1c
- source: US6195209B1
- example: Table 1c, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 1
- object: finite
- focal_length_mm: 13.4226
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

- Object at a distance of 991.436 from surface 1.
- Stop: surface 6.
- Aperture: 9.808 mm diameter at the stop.
- Field: object heights up to 762.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 130.7027 | 3.32 | ACRYLIC | asphere |
| 2 | 10.9287 | 18.25812 | air | asphere |
| 3 | -54.7993 | 1.66 | S-FPL51 |  |
| 4 | 78.0558 | 5.395 | LAF7 |  |
| 5 | -39.6992 | 16.00627 | air |  |
| 6 | infinity | 16.66916 | air | stop |
| 7 | -1557.545 | 7.885 | S-FPL51 |  |
| 8 | -20.3147 | 1.66 | FD6 |  |
| 9 | -49.6442 | 0.415 | air |  |
| 10 | 55.6114 | 8.3 | S-FPL51 |  |
| 11 | -34.2137 | 0.415 | air |  |
| 12 | 1158.2491 | 4.98 | ACRYLIC |  |
| 13 | -43.3343 | 4.88391 | air | asphere |
| 14 | infinity | 30 | BSC7 |  |
| 15 | infinity | 2.75 | SIO2 |  |
| 16 | infinity | 4.35566 | air |  |

Index at 587.6 nm: ACRYLIC 1.49174, S-FPL51 1.49700, LAF7 1.74950, FD6 1.80518, BSC7 1.51680, SIO2
1.45846.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 6.8149E-07 | 1.119E-08 | -7.1594E-11 | 5.3469E-14 | 1.0217E-16 | -6.2815E-20 |
| 2 | -0.87623 | 1.9588E-05 | -3.3366E-08 | 1.6125E-09 | -7.7623E-12 | -1.5088E-14 | 9.8917E-17 |
| 13 | 0 | 1.5546E-05 | 2.0202E-08 | -1.6352E-10 | 6.803E-13 | -1.2036E-15 | 8.931E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.4226 | mm | 0.0537 | printed | table |
| magnification | magnification |  | -0.0133 |  | 6e-05 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. All numbers are printed by the patent: distance and height of the
  object, the size of the stop and the distance of the picture.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The paraxial focus is 0.07 mm behind it.
- The index of each named glass was checked with the powers of the single lenses that the patent
  prints. The conic constants, aspheric terms and stop were checked with rays on the axis and at the
  edge of the picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
