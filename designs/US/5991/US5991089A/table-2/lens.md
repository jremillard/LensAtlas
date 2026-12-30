# Long projection lens for a large liquid crystal panel, 555-612 mm, F/4.5-4.7, table 2

- lens: US5991089A/table-2
- source: US5991089A
- example: Table 2, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 5
- object: finite
- focal_length_mm: see the table
- f_number: see the table
- magnification: see the table
- object_field_mm: 5100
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
- Stop: surface 12.
- Aperture: see the table.
- Field: object heights up to 2550. The largest one of each position is in the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d4 | d6 | d11 | d12 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 581.441 | 4.5 | -0.04 | 15244 | 2550 | 112.78 | 140.587 | 55.451 | -216.496 | 504.021 |
| 2 | 582.019 | 4.5 | -0.11 | 5997.26 | 940 | 112.82 | 143.373 | 55.451 | -176.092 | 503.946 |
| 3 | 582.486 | 4.7 | -0.16 | 4345.28 | 635 | 107.99 | 145.62 | 55.451 | -147.183 | 504.023 |
| 4 | 612.01 | 4.65 | -0.1169 | 5966.4 | 872 | 109.02 | 143.373 | 40.929 | -132 | 503.993 |
| 5 | 554.718 | 4.5 | -0.104 | 6017.35 | 982 | 112.93 | 143.373 | 70.036 | -215.74 | 504.019 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.4725 | 23 | ACRYLIC | asphere |
| 2 | 268.9281 | 6.37 | air | asphere |
| 3 | 185.702 | 11 | FD60 |  |
| 4 | 122.5292 | d4 | air |  |
| 5 | 999.8936 | 15 | BACD5 |  |
| 6 | -280.9443 | d6 | air |  |
| 7 | infinity | 15 | air |  |
| 8 | -465.4986 | 13 | BACD14 |  |
| 9 | -215.122 | 41.33 | air |  |
| 10 | -133.5451 | 9 | ACRYLIC | asphere |
| 11 | 1999.9999 | d11 | air | asphere |
| 12 | infinity | d12 | air | stop |

Index at 546.1 nm: ACRYLIC 1.49354, FD60 1.81263, BACD5 1.59142, BACD14 1.60548.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -7.2724E-09 | 2.0437E-12 | -4.3841E-16 | 2.1119E-20 | 2.7645E-24 | 4.6551E-31 |
| 2 | 0 | 2.5764E-08 | 4.6251E-12 | -1.0544E-15 | 1.3024E-19 | -3.7725E-24 | 3.5026E-29 |
| 10 | 0 | 1.0147E-07 | -2.0828E-11 | 8.703E-15 | -3.5103E-18 | 8.7106E-22 | -8.5534E-26 |
| 11 | 0 | 6.4862E-08 | -1.5431E-11 | 1.0319E-15 | 6.3748E-19 | -1.9275E-22 | 1.7923E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 581.441 | mm | 2.33 | printed | table |
| magnification_1 | magnification | position 1 | -0.04 |  | 0.00016 | printed | table |
| f_2 | focal length | position 2 | 582.019 | mm | 2.33 | printed | table |
| magnification_2 | magnification | position 2 | -0.11 |  | 0.00044 | printed | table |
| f_3 | focal length | position 3 | 582.486 | mm | 2.33 | printed | table |
| magnification_3 | magnification | position 3 | -0.16 |  | 0.00064 | printed | table |
| f_4 | focal length | position 4 | 612.01 | mm | 2.45 | printed | table |
| magnification_4 | magnification | position 4 | -0.1169 |  | 0.0004676 | printed | table |
| f_5 | focal length | position 5 | 554.718 | mm | 2.22 | printed | table |
| magnification_5 | magnification | position 5 | -0.104 |  | 0.000416 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. All numbers are printed by the patent: distance and height of the
  object, the size of the stop and the distance of the picture.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The patent prints the shift between the two, and it follows from the table
  within 0.29 mm.
- The index of each named glass was checked with the powers of the single lenses that the patent
  prints. The conic constants, aspheric terms and stop were checked with rays on the axis and at the
  edge of the picture.
- The patent does not print the index of the plastics and of most glasses. That of ACRYLIC (1.49354)
  follows from the printed powers of the single lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
