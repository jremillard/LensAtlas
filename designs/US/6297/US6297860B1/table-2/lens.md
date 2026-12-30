# Partly color corrected projection television lens, 74.9-75.3 mm, F/1.19-1.2, table 2

- lens: US6297860B1/table-2
- source: US6297860B1
- example: Table 2, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 2
- object: finite
- focal_length_mm: see the table
- f_number: see the table
- magnification: see the table
- object_field_mm: 1524
- wavelength_um: 0.5461
- reading: AI

## Description

A wide lens for a projection television with cathode ray tubes. A negative lens of styrene and a
positive one in the first group reduce the color fringes in part. It is coupled to the tube by a
liquid. By Corning Precision Lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are given by name, or as index / Abbe number. The index is that at the e line (546.1
  nm), see below the table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 7.97 behind surface 6, as printed in the patent.
- Aperture: see the table.
- Field: object heights up to 762. The largest one of each position is in the table.
- Image: surface 15, sphere with the radius -350.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d10 | d14 |
|---|---|---|---|---|---|---|---|---|
| 1 | 74.918 | 1.2 | -0.1074 | 769.89 | 635 | 75.631 | 29.416 | 0 |
| 2 | 75.344 | 1.19 | -0.0895 | 914.1 | 762 | 74.84 | 28.715 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.3529 | 5 | STYRENE | asphere |
| 2 | 60.1983 | 0.5 | air | asphere |
| 3 | 66.1998 | 13 | ACRYLIC | asphere |
| 4 | 101.6611 | 3.35577 | air | asphere |
| 5 | infinity | 5 | air |  |
| 6 | 92.1515 | 20 | SK18 |  |
| 7 | -101.3913 | 8.64185 | air |  |
| 8 | infinity | 0.1 | air |  |
| 9 | -188.4645 | 10 | ACRYLIC | asphere |
| 10 | -83.2324 | d10 | air | asphere |
| 11 | -48.8548 | 4 | ACRYLIC | asphere |
| 12 | -45 | 11.5 | 1.4474/50 |  |
| 13 | infinity | 14.6 | 1.563/50 |  |
| 14 | -350 | d14 | air |  |
| 15 | -350 |  |  | image |

Index at 546.1 nm: STYRENE 1.59495, ACRYLIC 1.49354, SK18 1.64128.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.5682E-06 | -8.8872E-10 | -4.0656E-13 | 4.1805E-17 | 1.7413E-19 | -4.5166E-23 |
| 2 | 0 | -1.2788E-09 | -3.0172E-12 | -5.7082E-15 | -6.9688E-18 | -6.8894E-21 | -4.5975E-24 |
| 3 | 0 | 5.5753E-08 | 1.0686E-10 | 1.6634E-13 | 2.2197E-17 | -3.0723E-20 | -4.5797E-23 |
| 4 | 0 | -8.3683E-07 | -9.8124E-10 | 1.0071E-13 | 1.2402E-16 | 2.2547E-19 | -1.2612E-22 |
| 9 | 0 | -1.8654E-07 | -1.4606E-10 | 3.302E-12 | -4.3894E-15 | 2.7316E-18 | -5.1357E-22 |
| 10 | 0 | -1.7405E-07 | 2.6987E-09 | -5.4255E-12 | 8.644E-15 | -6.7446E-18 | 2.2054E-21 |
| 11 | 0 | -7.2604E-06 | 1.3847E-08 | -3.01488E-11 | 3.5523E-14 | -2.1416E-17 | 4.9592E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 74.918 | mm | 0.3 | printed | table |
| magnification_1 | magnification | position 1 | -0.1074 |  | 0.0004296 | printed | table |
| f_2 | focal length | position 2 | 75.344 | mm | 0.301 | printed | table |
| magnification_2 | magnification | position 2 | -0.0895 |  | 0.000358 | printed | table |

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
