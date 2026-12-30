# Long projection lens for a liquid crystal or mirror panel, 515 mm, F/5.28, table 1

- lens: US5969874A/table-1
- source: US5969874A
- example: Table 1, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 3
- object: finite
- focal_length_mm: see the table
- f_number: see the table
- magnification: see the table
- object_field_mm: 11230
- wavelength_um: 0.5461
- reading: AI

## Description

A long lens for projecting the picture of a liquid crystal or micromirror panel from far away. It
has three groups and few elements, with one aspheric plastic lens or more in the first group. By
U.S. Precision Lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are given by name, or as index / Abbe number. The index is that at the e line (546.1
  nm), see below the table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Aperture: see the table.
- Field: object heights up to 5615. The largest one of each position is in the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d4 | d8 | d9 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 514.956 | 5.28 | -0.03 | 17820.4 | 5615 | 64.878 | 84.377 | -69.197 | 340.005 |
| 2 | 515.132 | 5.28 | -0.1 | 5803.75 | 1685.3 | 64.931 | 87.132 | -33.674 | 340.005 |
| 3 | 515.006 | 5.28 | -0.05 | 10954.5 | 3370 | 64.884 | 85.161 | -58.998 | 340.005 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 145.6603 | 20 | ACRYLIC | asphere |
| 2 | 771.1563 | 8.16629 | air | asphere |
| 3 | -343.2301 | 10 | STYRENE |  |
| 4 | 529.631 | d4 | air | asphere |
| 5 | 243.9732 | 20 | BK7 |  |
| 6 | -243.9732 | 97.41089 | air |  |
| 7 | -105.3823 | 5.5 | SK5 |  |
| 8 | -366.2086 | d8 | air |  |
| 9 | infinity | d9 | air | stop |

Index at 546.1 nm: ACRYLIC 1.49354, STYRENE 1.59495, BK7 1.51872, SK5 1.59142.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.1941E-08 | 1.1394E-12 | -9.4992E-16 | -5.696E-20 | 1.1729E-24 | -5.2932E-28 |
| 2 | 0 | -1.1391E-07 | 1.33E-11 | -3.3639E-15 | 4.442E-19 | -3.2536E-23 | 1.2845E-27 |
| 4 | 0 | 5.6668E-08 | -5.2761E-12 | 3.704E-16 | -5.8822E-20 | -7.7815E-24 | 2.6646E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 514.956 | mm | 2.06 | printed | table |
| magnification_1 | magnification | position 1 | -0.03 |  | 0.00012 | printed | table |
| f_2 | focal length | position 2 | 515.132 | mm | 2.06 | printed | table |
| magnification_2 | magnification | position 2 | -0.1 |  | 0.0004 | printed | table |
| f_3 | focal length | position 3 | 515.006 | mm | 2.06 | printed | table |
| magnification_3 | magnification | position 3 | -0.05 |  | 0.0002 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. All numbers are printed by the patent: distance and height of the
  object, the size of the stop and the distance of the picture.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The patent prints the shift between the two, and it follows from the table
  within 0.45 mm.
- The index of each named glass was checked with the powers of the single lenses that the patent
  prints. The conic constants, aspheric terms and stop were checked with rays on the axis and at the
  edge of the picture.
- The patent does not print the index of the plastics and of most glasses. That of ACRYLIC (1.49354)
  follows from the printed powers of the single lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
