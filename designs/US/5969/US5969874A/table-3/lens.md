# Long projection lens for a liquid crystal or mirror panel, 384-385 mm, F/5.75, table 3

- lens: US5969874A/table-3
- source: US5969874A
- example: Table 3, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 2
- object: finite
- focal_length_mm: see the table
- f_number: see the table
- magnification: see the table
- object_field_mm: 3370.6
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
- Stop: surface 7.
- Aperture: see the table.
- Field: object heights up to 1685.3. The largest one of each position is in the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d4 | d11 |
|---|---|---|---|---|---|---|---|---|
| 1 | 383.676 | 5.75 | -0.19 | 2444.74 | 887 | 70.863 | 18.713 | 300.266 |
| 2 | 385.052 | 5.75 | -0.1 | 4280.01 | 1685.3 | 63.949 | 17.672 | 267.48 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.4208 | 24.54543 | ACRYLIC | asphere |
| 2 | 175.8292 | 15.09344 | air | asphere |
| 3 | -359.8547 | 9.81817 | STYRENE |  |
| 4 | 159.2121 | d4 | air | asphere |
| 5 | 137.6614 | 20.45452 | BK7 |  |
| 6 | -123.2003 | 7.44364 | air |  |
| 7 | infinity | 45.18737 | air | stop |
| 8 | -60.7926 | 4.09091 | SK18 |  |
| 9 | -172.5408 | 0.40909 | air |  |
| 10 | -119.8987 | 8.18181 | F2 |  |
| 11 | -84.5813 | d11 | air |  |

Index at 546.1 nm: ACRYLIC 1.49354, STYRENE 1.59495, BK7 1.51872, SK18 1.64128, F2 1.62408.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.1374E-07 | -1.5369E-11 | -4.0794E-15 | -8.8952E-19 | -1.4217E-22 | -5.0944E-26 |
| 2 | 0 | -4.3679E-09 | 7.7379E-11 | -2.1796E-14 | 8.2862E-18 | -8.2641E-22 | -2.2717E-26 |
| 4 | 0 | -8.2574E-08 | -4.9966E-11 | -3.7277E-16 | -3.8757E-18 | 1.2593E-21 | 4.3922E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 383.676 | mm | 1.53 | printed | table |
| magnification_1 | magnification | position 1 | -0.19 |  | 0.00076 | printed | table |
| f_2 | focal length | position 2 | 385.052 | mm | 1.54 | printed | table |
| magnification_2 | magnification | position 2 | -0.1 |  | 0.0004 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. All numbers are printed by the patent: distance and height of the
  object, the size of the stop and the distance of the picture.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The patent prints the shift between the two, and it follows from the table
  within 0.31 mm.
- The index of each named glass was checked with the powers of the single lenses that the patent
  prints. The conic constants, aspheric terms and stop were checked with rays on the axis and at the
  edge of the picture.
- The patent does not print the index of the plastics and of most glasses. That of ACRYLIC (1.49354)
  follows from the printed powers of the single lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
