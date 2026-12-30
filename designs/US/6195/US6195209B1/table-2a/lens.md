# Projection lens with small lateral color for a small panel, 12 mm, F/5, table 2A

- lens: US6195209B1/table-2a
- source: US6195209B1
- example: Table 2a, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 1
- object: finite
- focal_length_mm: 12.0272
- f_number: 5.0
- magnification: -0.0235
- object_field_mm: 762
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

- Object at a distance of 497.445 from surface 1.
- Stop: surface 6.
- Aperture: 5.074 mm diameter at the stop.
- Field: object heights up to 381.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -186.0847 | 3 | ACRYLIC | asphere |
| 2 | 11.2883 | 15.69341 | air | asphere |
| 3 | -271.4427 | 1.5 | FCD1 |  |
| 4 | 9.5378 | 4 | FF5 |  |
| 5 | -456.3765 | 8.34007 | air |  |
| 6 | infinity | 10.75956 | air | stop |
| 7 | -91.6778 | 9 | S-FPL53 |  |
| 8 | -10.0114 | 1.8 | NBFD15 |  |
| 9 | -23.3591 | 0.5 | air |  |
| 10 | 61.9879 | 8 | FC5 |  |
| 11 | -19.0062 | 0.5 | air |  |
| 12 | -131.7084 | 4 | ACRYLIC |  |
| 13 | -36.027 | 1.44958 | air | asphere |
| 14 | infinity | 25.4 | SF1 |  |
| 15 | infinity | 25.4 | BK7 |  |
| 16 | infinity | 1.35 | BK7 |  |
| 17 | infinity | -0.01237 | air |  |

Index at 587.6 nm: ACRYLIC 1.49174, FCD1 1.49700, FF5 1.59270, S-FPL53 1.43875, NBFD15 1.80610, FC5
1.48749, SF1 1.71736, BK7 1.51680.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.8743E-04 | -1.0081E-06 | 1.1545E-09 | 1.136E-11 | -4.0909E-14 | 4.4384E-17 |
| 2 | -0.1644 | 1.7734E-04 | 1.38E-06 | -9.4574E-09 | -1.9479E-10 | -8.2983E-13 | 3.1606E-14 |
| 13 | 0 | 2.2974E-05 | -9.6651E-09 | 4.4534E-10 | -9.3065E-13 | -8.7352E-15 | 6.8537E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.0272 | mm | 0.0481 | printed | table |
| magnification | magnification |  | -0.0235 |  | 9.4e-05 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. All numbers are printed by the patent: distance and height of the
  object, the size of the stop and the distance of the picture.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The paraxial focus is 0.04 mm behind it.
- The index of each named glass was checked with the powers of the single lenses that the patent
  prints. The conic constants, aspheric terms and stop were checked with rays on the axis and at the
  edge of the picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
