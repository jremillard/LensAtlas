# Projection lens with small lateral color for a small panel, 13.3 mm, F/3, table 1E

- lens: US6195209B1/table-1e
- source: US6195209B1
- example: Table 1e, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 1
- object: finite
- focal_length_mm: 13.2791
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

- Object at a distance of 979.493 from surface 1.
- Stop: surface 6.
- Aperture: 10.628 mm diameter at the stop.
- Field: object heights up to 762.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.8525 | 3.32 | ACRYLIC | asphere |
| 2 | 11.5697 | 19.57361 | air | asphere |
| 3 | -50.1666 | 1.66 | TAF1 |  |
| 4 | 25.1662 | 5.395 | FD8 |  |
| 5 | -32.4216 | 16.81906 | air |  |
| 6 | infinity | 17.81341 | air | stop |
| 7 | 2898.289 | 7.885 | S-FPL53 |  |
| 8 | -17.8509 | 1.66 | NBFD15 |  |
| 9 | -44.3692 | 0.415 | air |  |
| 10 | 67.9928 | 8.3 | S-FPL53 |  |
| 11 | -28.1136 | 0.415 | air |  |
| 12 | 4802.4648 | 4.98 | ACRYLIC |  |
| 13 | -39.5799 | 13.18499 | air | asphere |
| 14 | infinity | 30 | BSC7 |  |
| 15 | infinity | 2.75 | SIO2 |  |
| 16 | infinity | 5.02004 | air |  |

Index at 587.6 nm: ACRYLIC 1.49174, TAF1 1.77250, FD8 1.68893, S-FPL53 1.43875, NBFD15 1.80610, BSC7
1.51680, SIO2 1.45846.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.4193E-06 | 1.6999E-08 | -6.6477E-11 | 2.8634E-14 | -6.2845E-18 | 2.344E-19 |
| 2 | -0.87623 | 2.5202E-05 | -1.8176E-08 | 1.6793E-09 | -5.9882E-12 | -8.5168E-15 | 5.7833E-17 |
| 13 | 0 | 1.2319E-05 | 1.7274E-08 | -1.3959E-10 | 6.8649E-13 | -1.5802E-15 | 1.645E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.2791 | mm | 0.0531 | printed | table |
| magnification | magnification |  | -0.0133 |  | 6e-05 | printed | table |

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
