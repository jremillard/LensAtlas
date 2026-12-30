# Long projection lens for a large liquid crystal panel, 543-707 mm, F/4-4.4, table 1

- lens: US5991089A/table-1
- source: US5991089A
- example: Table 1, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere, ideal lens
- materials: glass names
- configurations: 5
- object: finite
- focal_length_mm: see the table
- f_number: see the table
- magnification: see the table
- object_field_mm: 7420
- wavelength_um: 0.5461
- reading: AI

## Description

A long lens for projecting the picture of a large liquid crystal panel. It has five elements. The
focal length can be changed a little and the lens focused by moving the groups. By U.S. Precision
Lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are given by name, or as index / Abbe number. The index is that at the e line (546.1
  nm), see below the table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Aperture: see the table.
- Field: object heights up to 3710. The largest one of each position is in the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d4 | d6 | d10 | d14 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 627.485 | 4 | -0.11 | 5200.63 | 1350 | 80.981 | 115.081 | 56.378 | -37.017 | 9.999 |
| 2 | 542.999 | 4 | -0.04 | 13225.3 | 3710 | 81.007 | 111.879 | 56.378 | -74.519 | 9.992 |
| 3 | 706.65 | 4.3 | -0.16 | 3769.4 | 925 | 75.241 | 116.995 | 56.378 | -9.88 | 9.995 |
| 4 | 670.653 | 4.4 | -0.1157 | 5185.62 | 1291 | 73.704 | 115.081 | 46 | -4.75 | 10.009 |
| 5 | 565.174 | 4.1 | -0.101 | 5239.96 | 1471 | 78.86 | 115.081 | 75 | -88 | 10.093 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 134.9605 | 45 | ACRYLIC |  |
| 2 | even asphere | 348.1941 | 8.62976 | air |  |
| 3 | sphere | 230.1574 | 13 | FD60 |  |
| 4 | sphere | 136.5336 | d4 | air |  |
| 5 | sphere | 521.2834 | 23 | FC5 |  |
| 6 | sphere | -217.2857 | d6 | air |  |
| 7 | sphere | -401.1839 | 11 | FEL6 |  |
| 8 | sphere | -185.1807 | 27.793 | air |  |
| 9 | even asphere | -128.3218 | 8 | ACRYLIC |  |
| 10 | sphere | 2115.1861 | d10 | air |  |
| 11 | sphere | infinity | 321.37 | air | stop |
| 12 | sphere | infinity | 2 | ACRYLIC |  |
| 13 | sphere | infinity | 0 | air | flat back of the Fresnel lens |
| 14 | ideal lens | infinity | d14 | air | focal length 294.01 |

Index at 546.1 nm: ACRYLIC 1.49354, FD60 1.81263, FC5 1.48914, FEL6 1.53431.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.5457E-08 | 3.056E-12 | -3.7466E-16 | 1.1699E-20 | 2.0202E-24 | -1.0151E-28 |
| 2 | 0 | 2.1531E-08 | 9.8359E-12 | -1.979E-15 | 2.645E-19 | -1.5527E-23 | 3.4627E-28 |
| 9 | 0 | 4.3896E-08 | -6.3309E-11 | 9.1509E-14 | -6.5759E-17 | 2.3749E-20 | -3.388E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 627.485 | mm | 2.51 | printed | table |
| magnification_1 | magnification | position 1 | -0.11 |  | 0.00044 | printed | table |
| f_2 | focal length | position 2 | 542.999 | mm | 2.17 | printed | table |
| magnification_2 | magnification | position 2 | -0.04 |  | 0.00016 | printed | table |
| f_3 | focal length | position 3 | 706.65 | mm | 2.83 | printed | table |
| magnification_3 | magnification | position 3 | -0.16 |  | 0.00064 | printed | table |
| f_4 | focal length | position 4 | 670.653 | mm | 2.68 | printed | table |
| magnification_4 | magnification | position 4 | -0.1157 |  | 0.0004628 | printed | table |
| f_5 | focal length | position 5 | 565.174 | mm | 2.26 | printed | table |
| magnification_5 | magnification | position 5 | -0.101 |  | 0.000404 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. All numbers are printed by the patent: distance and height of the
  object, the size of the stop and the distance of the picture.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The patent prints the shift between the two, and it follows from the table
  within 0.23 mm.
- The index of each named glass was checked with the powers of the single lenses that the patent
  prints. The conic constants, aspheric terms and stop were checked with rays on the axis and at the
  edge of the picture.
- The patent does not print the index of the plastics and of most glasses. That of ACRYLIC (1.49354)
  follows from the printed powers of the single lenses.
- The last lens is a Fresnel lens in front of the panel, 2 mm thick. The patent prints it as if it
  were a smooth lens (radius -145.176, conic constant -1). A Fresnel lens has the power of such a
  lens but is flat, so here a flat plate and an ideal lens with its printed focal length stand for
  it.
- The table was read by an AI from the text of the patent and traced before it was taken.
