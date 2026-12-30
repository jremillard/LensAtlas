# Long projection lens for a liquid crystal or mirror panel, 582 mm, F/4.5-4.6, table 4

- lens: US6301057B1/table-4
- source: US6301057B1
- example: Table 4, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 3
- object: finite
- focal_length_mm: see the table
- f_number: see the table
- magnification: see the table
- object_field_mm: 10200
- wavelength_um: 0.5461
- reading: AI

## Description

A long lens for projecting the picture of a liquid crystal or micromirror panel from far away. It
has three groups. The enlargement and the focal length are changed by moving them. By Corning
Precision Lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are given by name, or as index / Abbe number. The index is that at the e line (546.1
  nm), see below the table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Aperture: see the table.
- Field: object heights up to 5100. The largest one of each position is in the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d2 | d6 | d10 | d12 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 582 | 4.5 | -0.02 | 29701.2 | 5100 | 112.66 | 78.21 | 98.959 | -160 | 503.994 |
| 2 | 582.015 | 4.6 | -0.11 | 5890.56 | 940 | 110.29 | 79.754 | 98.959 | -108.039 | 503.862 |
| 3 | 582.012 | 4.5 | -0.07 | 8914.33 | 1460 | 112.73 | 79.42 | 98.959 | -131.082 | 504.01 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 152.0189 | 23.9 | ACRYLIC | asphere |
| 2 | 144.8473 | d2 | air | asphere |
| 3 | -3900.0001 | 12 | FD14 |  |
| 4 | 323.5706 | 17.50377 | air |  |
| 5 | 374.5398 | 31 | BACD18 |  |
| 6 | -184.956 | d6 | air |  |
| 7 | -266.9933 | 12.5 | BACD18 |  |
| 8 | -198.9568 | 12.51129 | air |  |
| 9 | infinity | 30 | air |  |
| 10 | -184.7593 | 9 | FC5 |  |
| 11 | 3900.0001 | d10 | air |  |
| 12 | infinity | d12 | air | stop |

Index at 546.1 nm: ACRYLIC 1.49354, FD14 1.76866, BACD18 1.64129, FC5 1.48914.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.5 | 9.3495E-09 | -7.0233E-12 | -6.52E-16 | 5.8269E-21 | -1.2053E-24 | 3.0711E-28 |
| 2 | 0 | 4.8705E-08 | -8.3045E-12 | -7.3948E-16 | -7.2417E-20 | 1.232E-23 | -9.8789E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 582 | mm | 2.33 | printed | table |
| magnification_1 | magnification | position 1 | -0.02 |  | 8e-05 | printed | table |
| f_2 | focal length | position 2 | 582.015 | mm | 2.33 | printed | table |
| magnification_2 | magnification | position 2 | -0.11 |  | 0.00044 | printed | table |
| f_3 | focal length | position 3 | 582.012 | mm | 2.33 | printed | table |
| magnification_3 | magnification | position 3 | -0.07 |  | 0.00028 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. All numbers are printed by the patent: distance and height of the
  object, the size of the stop and the distance of the picture.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The patent prints the shift between the two, and it follows from the table
  within 0.11 mm.
- The index of each named glass was checked with the powers of the single lenses that the patent
  prints. The conic constants, aspheric terms and stop were checked with rays on the axis and at the
  edge of the picture.
- The patent does not print the index of the plastics and of most glasses. That of ACRYLIC (1.49354)
  follows from the printed powers of the single lenses.
- Surface 10: the text has "Space 3" for its thickness, as for surface 11. That belongs to surface
  11 only. The thickness 9 follows from the length of the lens that the patent prints (BRL).
- The table gives the conic constant to surface 2, but marks surface 1 as the conic one. It belongs
  to surface 1: only then the light on the axis meets in one point (otherwise it misses by 15 mm).
- The table was read by an AI from the text of the patent and traced before it was taken.
