# Long projection lens for a liquid crystal or mirror panel, 581-583 mm, F/5.17-5.33, table 2

- lens: US6301057B1/table-2
- source: US6301057B1
- example: Table 2, in text.md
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
- Stop: surface 11.
- Aperture: see the table.
- Field: object heights up to 5100. The largest one of each position is in the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d2 | d6 | d10 | d11 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 582.607 | 5.17 | -0.02 | 29756.9 | 5100 | 97.951 | 89.735 | 108.498 | -160 | 503.021 |
| 2 | 581.102 | 5.33 | -0.11 | 5915.35 | 940 | 95.056 | 90.505 | 108.498 | -108.335 | 503.99 |
| 3 | 582.973 | 5.17 | -0.07 | 8940.83 | 1460 | 98.006 | 90.347 | 108.498 | -131.356 | 503.994 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -185148.7093 | 14.97 | ACRYLIC |  |
| 2 | 550.2681 | d2 | air | asphere |
| 3 | 483.8345 | 11 | F8 |  |
| 4 | 192.2149 | 4.73853 | air |  |
| 5 | 207.6194 | 33.6 | FCD1 |  |
| 6 | -184.7353 | d6 | air |  |
| 7 | -274.0555 | 12 | BACD5 |  |
| 8 | -160.3742 | 57.42358 | air |  |
| 9 | -135.8544 | 8 | FC5 |  |
| 10 | 3900.0001 | d10 | air |  |
| 11 | infinity | d11 | air | stop |

Index at 546.1 nm: ACRYLIC 1.49354, F8 1.59913, FCD1 1.49845, BACD5 1.59142, FC5 1.48914.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.5 | 6.1378E-08 | 2.4418E-12 | -5.506E-16 | 3.2694E-19 | -7.2524E-23 | 5.7428E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 582.607 | mm | 2.33 | printed | table |
| magnification_1 | magnification | position 1 | -0.02 |  | 8e-05 | printed | table |
| f_2 | focal length | position 2 | 581.102 | mm | 2.32 | printed | table |
| magnification_2 | magnification | position 2 | -0.11 |  | 0.00044 | printed | table |
| f_3 | focal length | position 3 | 582.973 | mm | 2.33 | printed | table |
| magnification_3 | magnification | position 3 | -0.07 |  | 0.00028 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. All numbers are printed by the patent: distance and height of the
  object, the size of the stop and the distance of the picture.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The patent prints the shift between the two, and it follows from the table
  within 0.87 mm.
- The index of each named glass was checked with the powers of the single lenses that the patent
  prints. The conic constants, aspheric terms and stop were checked with rays on the axis and at the
  edge of the picture.
- The patent does not print the index of the plastics and of most glasses. That of ACRYLIC (1.49354)
  follows from the printed powers of the single lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
