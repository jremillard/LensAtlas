# Wide projection television lens, 66.7-67 mm, F/1.12, table 4

- lens: US5808804A/table-4
- source: US5808804A
- example: Table 4, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 2
- object: finite
- focal_length_mm: see the table
- f_number: see the table
- magnification: see the table
- object_field_mm: 1397
- wavelength_um: 0.5461
- reading: AI

## Description

A wide and bright lens for a projection television with three cathode ray tubes. One such lens
stands in front of each tube. It is coupled to the tube by a liquid. The weak negative second lens
lifts the contrast of sagittal lines at the edge. By U.S. Precision Lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are given by name, or as index / Abbe number. The index is that at the e line (546.1
  nm), see below the table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 12.28 behind surface 5, as printed in the patent.
- Aperture: see the table.
- Field: object heights up to 698.5. The largest one of each position is in the table.
- Image: surface 15, sphere with the radius -350.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d10 | d14 |
|---|---|---|---|---|---|---|---|---|
| 1 | 66.6864 | 1.12 | -0.1128 | 658.093 | 613.4 | 74.882 | 27.083 | 0 |
| 2 | 67.0114 | 1.12 | -0.0991 | 743.646 | 698.5 | 74.12 | 26.579 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.7223 | 8 | STYRENE | asphere |
| 2 | 361.1625 | 4.29159 | air | asphere |
| 3 | -248.8336 | 6 | STYRENE | asphere |
| 4 | 96.6956 | 0.5 | air | asphere |
| 5 | 96.3719 | 18.93274 | BACD18 |  |
| 6 | -96.3719 | 0.5 | air |  |
| 7 | 59.6381 | 7 | ACRYLIC | asphere |
| 8 | 73.746 | 7.29646 | air | asphere |
| 9 | 630.1397 | 10 | ACRYLIC | asphere |
| 10 | -78.2915 | d10 | air | asphere |
| 11 | -40.9837 | 4 | ACRYLIC | asphere |
| 12 | -41.3 | 9 | 1.433/50 |  |
| 13 | infinity | 13.1 | 1.566/50 |  |
| 14 | -350 | d14 | air |  |
| 15 | -350 |  |  | image |

Index at 546.1 nm: STYRENE 1.59495, BACD18 1.64129, ACRYLIC 1.49354.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.0702E-06 | -6.0534E-10 | 4.7302E-14 | 8.7022E-17 | 1.7536E-20 | 2.4543E-23 |
| 2 | 0 | -9.0896E-07 | 2.8371E-09 | -4.0459E-13 | 3.1778E-16 | -1.1017E-18 | 4.2539E-22 |
| 3 | 0 | 2.5026E-06 | 7.8734E-10 | -4.3261E-13 | -6.674E-16 | -5.1589E-19 | 3.0118E-22 |
| 4 | 0 | 8.6374E-07 | -2.2925E-09 | 2.6467E-13 | -1.2023E-16 | 6.2579E-21 | 8.8362E-23 |
| 7 | 0 | -4.156E-06 | 3.706E-09 | -4.2118E-12 | -1.5824E-16 | 6.5362E-19 | 5.4656E-22 |
| 8 | 0 | -3.6525E-06 | -7.564E-11 | -6.6934E-13 | -1.3326E-15 | 4.3664E-19 | 7.9491E-22 |
| 9 | 0 | -7.3001E-07 | 6.0194E-10 | 5.2717E-12 | -8.7998E-15 | 7.9791E-18 | -2.6947E-21 |
| 10 | 0 | 6.1664E-07 | 4.2629E-09 | -8.9931E-12 | 1.7183E-14 | -1.1904E-17 | 2.7699E-21 |
| 11 | 0 | -8.1718E-06 | 1.8833E-08 | -3.7507E-11 | 4.1526E-14 | -2.3411E-17 | 4.8657E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 66.6864 | mm | 0.267 | printed | table |
| magnification_1 | magnification | position 1 | -0.1128 |  | 0.0004512 | printed | table |
| f_2 | focal length | position 2 | 67.0114 | mm | 0.268 | printed | table |
| magnification_2 | magnification | position 2 | -0.0991 |  | 0.0003964 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. All numbers are printed by the patent: distance and height of the
  object, the size of the stop and the distance of the picture.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The patent prints the shift between the two, and it follows from the table
  within 0.01 mm.
- The index of each named glass was checked with the powers of the single lenses that the patent
  prints. The conic constants, aspheric terms and stop were checked with rays on the axis and at the
  edge of the picture.
- The patent does not print the index of the plastics and of most glasses. That of ACRYLIC (1.49354)
  follows from the printed powers of the single lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
