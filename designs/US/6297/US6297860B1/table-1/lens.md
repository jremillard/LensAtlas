# Partly color corrected projection television lens, 77.3-77.8 mm, F/1.21-1.23, table 1

- lens: US6297860B1/table-1
- source: US6297860B1
- example: Table 1, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere, conic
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
- Stop: -4.67 behind surface 5, as printed in the patent.
- Aperture: see the table.
- Field: object heights up to 762. The largest one of each position is in the table.
- Image: surface 14, sphere with the radius -350.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d9 | d13 |
|---|---|---|---|---|---|---|---|---|
| 1 | 77.33 | 1.23 | -0.1074 | 797.27 | 635 | 77.872 | 26.426 | 0 |
| 2 | 77.819 | 1.21 | -0.0895 | 946.72 | 762 | 77.482 | 25.686 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.4152 | 7 | STYRENE | asphere |
| 2 | 61.499 | 1.00352 | air | asphere |
| 3 | 65.2526 | 13 | ACRYLIC | asphere |
| 4 | 144.1335 | 12.8988 | air | asphere |
| 5 | 75.8167 | 20 | SK5 |  |
| 6 | -105.1768 | 0.2 | air |  |
| 7 | infinity | 8.60337 | air |  |
| 8 | -125.8289 | 10 | ACRYLIC | asphere |
| 9 | -95.7773 | d9 | air | asphere |
| 10 | -44.4784 | 4 | ACRYLIC | asphere |
| 11 | -44 | 10 | 1.423/50 |  |
| 12 | infinity | 14.6 | 1.563/50 |  |
| 13 | -350 | d13 | air |  |
| 14 | -350 |  |  | image |

Index at 546.1 nm: STYRENE 1.59495, ACRYLIC 1.49354, SK5 1.59142.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.0861E-06 | -4.6061E-10 | -1.6847E-13 | -7.9765E-17 | 6.5207E-20 | -8.3615E-24 |
| 2 | 0.63398 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0.70767 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | -6.3055E-07 | -7.9726E-10 | -5.8507E-14 | 1.6704E-17 | 2.9988E-19 | -1.5254E-22 |
| 8 | 0 | 4.4531E-07 | -1.0971E-09 | 4.4062E-12 | -4.4536E-15 | 2.2309E-18 | -4.9618E-22 |
| 9 | 0 | 5.5645E-07 | 3.3468E-09 | -6.0536E-12 | 9.1895E-15 | -6.3376E-18 | 1.6546E-21 |
| 10 | 0 | -5.7493E-06 | 1.3479E-08 | -3.1054E-11 | 3.6189E-14 | -2.0704E-17 | 4.4979E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 77.33 | mm | 0.309 | printed | table |
| magnification_1 | magnification | position 1 | -0.1074 |  | 0.0004296 | printed | table |
| f_2 | focal length | position 2 | 77.819 | mm | 0.311 | printed | table |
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
- Asphere of surface 1: A12 is printed as 6.5207E-29. 6.5207E-20 is taken: the light on the axis
  then meets within 0.1 mm, while with the printed number the outer rays do not pass the lens. No
  other power of ten does it.
- The table was read by an AI from the text of the patent and traced before it was taken.
