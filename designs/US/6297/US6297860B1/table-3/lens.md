# Partly color corrected projection television lens, 74.9-75.4 mm, F/1.19-1.2, table 3

- lens: US6297860B1/table-3
- source: US6297860B1
- example: Table 3, in text.md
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
- Stop: 10.18 behind surface 5, as printed in the patent.
- Aperture: see the table.
- Field: object heights up to 762. The largest one of each position is in the table.
- Image: surface 14, sphere with the radius -350.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d9 | d13 |
|---|---|---|---|---|---|---|---|---|
| 1 | 74.882 | 1.2 | -0.1074 | 771.31 | 635 | 74.882 | 25.827 | -0.004 |
| 2 | 75.354 | 1.19 | -0.0895 | 916.02 | 762 | 74.133 | 25.115 | -0.004 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.158 | 5 | STYRENE | asphere |
| 2 | 60 | 10 | ACRYLIC |  |
| 3 | 85.39 | 4.77696 | air | asphere |
| 4 | infinity | 5 | air |  |
| 5 | 87.6719 | 20 | SK18 |  |
| 6 | -111.6353 | 12.84178 | air |  |
| 7 | infinity | 0.1 | air |  |
| 8 | -353.2924 | 10 | ACRYLIC | asphere |
| 9 | -90.3933 | d9 | air | asphere |
| 10 | -45.984 | 4 | ACRYLIC | asphere |
| 11 | -45 | 11.5 | 1.4474/50 |  |
| 12 | infinity | 14.6 | 1.563/50 |  |
| 13 | -350 | d13 | air |  |
| 14 | -350 |  |  | image |

Index at 546.1 nm: STYRENE 1.59495, ACRYLIC 1.49354, SK18 1.64128.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.6137E-06 | -9.3026E-10 | -4.237E-13 | 6.9489E-17 | 1.8182E-19 | -5.1822E-23 |
| 3 | 0 | -9.0208E-07 | -1.4302E-09 | -3.1208E-16 | 1.4607E-16 | 2.6774E-19 | -1.1444E-22 |
| 8 | 0 | 5.8996E-08 | -7.7972E-10 | 3.5734E-12 | -4.0936E-15 | 2.7666E-18 | -6.688E-22 |
| 9 | 0 | -3.9337E-08 | 2.5609E-09 | -5.1742E-12 | 8.6565E-15 | -6.7957E-18 | 2.2546E-21 |
| 10 | 0 | -6.4458E-06 | 1.3223E-08 | -2.9071E-11 | 3.5175E-14 | -2.2029E-17 | 5.3207E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 74.882 | mm | 0.3 | printed | table |
| magnification_1 | magnification | position 1 | -0.1074 |  | 0.0004296 | printed | table |
| f_2 | focal length | position 2 | 75.354 | mm | 0.301 | printed | table |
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
