# Color corrected projection lens for flight simulators, 132 mm, F/1.13, table 2

- lens: US6141154A/table-2
- source: US6141154A
- example: Table 2, in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 2
- object: finite
- focal_length_mm: see the table
- f_number: see the table
- magnification: see the table
- object_field_mm: 4690
- wavelength_um: 0.5461
- reading: AI

## Description

A very bright and wide lens that throws the picture of a cathode ray tube on the screen of a flight
simulator, about 4 m away. It is coupled to the tube by a liquid, is corrected for color, and is
focused with one space between its groups. By U.S. Precision Lens.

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
- Field: object heights up to 2345. The largest one of each position is in the table.
- Image: surface 25, sphere with the radius 3657.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d9 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 131.64 | 1.13 | -0.0367 | 3603.7 | 2100 | 188.1 | 22 | 3.52 |
| 2 | 131.51 | 1.13 | -0.032 | 4120.6 | 2345 | 186.904 | 20.4 | 2.94 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23000.0007 | 16 | ACRYLIC | asphere |
| 2 | 244.4418 | 43 | air | asphere |
| 3 | -489.7119 | 14 | FC5 |  |
| 4 | 489.7119 | 8.9 | air |  |
| 5 | 341.6551 | 16 | ACRYLIC | asphere |
| 6 | 460.3655 | 62.55 | air | asphere |
| 7 | infinity | 1.7 | air | stop |
| 8 | 1215.308 | 32 | BACD18 |  |
| 9 | -225.2786 | d9 | air |  |
| 10 | 232.9944 | 42 | BACD18 |  |
| 11 | -571.8435 | 0.48 | air |  |
| 12 | 347.0329 | 32.8 | BACD5 |  |
| 13 | -429.4207 | 0.04 | air |  |
| 14 | -428.157 | 11 | FD6 |  |
| 15 | 163.6727 | 48 | BSC7 |  |
| 16 | -314.1584 | 7 | air |  |
| 17 | -468.2473 | 17 | ACRYLIC | asphere |
| 18 | -322.76 | 79.09586 | air | asphere |
| 19 | -101.3095 | 5 | ACRYLIC | asphere |
| 20 | -2731.248 | d20 | air |  |
| 21 | infinity | 7 | BAC1 |  |
| 22 | infinity | 4.3 | 1.42/55 |  |
| 23 | infinity | 7 | 1.539/57 |  |
| 24 | infinity | 0 | air |  |
| 25 | 3657 |  |  | image |

Index at 546.1 nm: ACRYLIC 1.49354, FC5 1.48914, BACD18 1.64129, BACD5 1.59142, FD6 1.81272, BSC7
1.51872, BAC1 1.57487.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 9.6035E-08 | -5.4951E-12 | 1.73E-16 | 4.2606E-21 | -1.9314E-24 | 7.5004E-29 |
| 2 | 4 | 8.9656E-08 | 5.5927E-13 | -2.4936E-16 | 4.5669E-20 | 4.1155E-24 | -5.9595E-28 |
| 5 | -25 | -2.2151E-08 | -3.6015E-12 | 8.1074E-16 | 6.5546E-20 | -6.6674E-24 | 3.4103E-30 |
| 6 | 0 | 1.4294E-08 | 1.3153E-12 | 4.75E-16 | 5.7685E-21 | -1.1578E-25 | -2.1265E-28 |
| 17 | 0 | 1.0488E-08 | -1.0919E-11 | -2.5443E-16 | -3.517E-21 | 1.4947E-24 | 7.7832E-29 |
| 18 | -12 | 1.6872E-08 | -8.6191E-12 | -6.0153E-16 | 1.5494E-20 | 4.4859E-24 | -1.7395E-28 |
| 19 | 0 | 9.1806E-08 | 8.9085E-12 | -7.4104E-15 | 1.5734E-18 | -8.9131E-23 | -3.3942E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 131.64 | mm | 0.527 | printed | table |
| magnification_1 | magnification | position 1 | -0.0367 |  | 0.0001468 | printed | table |
| f_2 | focal length | position 2 | 131.51 | mm | 0.526 | printed | table |
| magnification_2 | magnification | position 2 | -0.032 |  | 0.000128 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. All numbers are printed by the patent: distance and height of the
  object, the size of the stop and the distance of the picture.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The paraxial focus is 0.25 mm behind it.
- The index of each named glass was checked with the powers of the single lenses that the patent
  prints. The conic constants, aspheric terms and stop were checked with rays on the axis and at the
  edge of the picture.
- The patent does not print the index of the plastics and of most glasses. That of ACRYLIC (1.49354)
  follows from the printed powers of the single lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
