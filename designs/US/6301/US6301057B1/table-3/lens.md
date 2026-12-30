# Long projection lens for a liquid crystal or mirror panel, 582 mm, F/5.17-5.33, table 3

- lens: US6301057B1/table-3
- source: US6301057B1
- example: Table 3, in text.md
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
| 1 | 582.174 | 5.17 | -0.02 | 29725.5 | 5100 | 97.925 | 97.24 | 101.191 | -160.03 | 503.997 |
| 2 | 581.997 | 5.33 | -0.11 | 5906.22 | 940 | 95.014 | 98.383 | 101.191 | -107.978 | 503.995 |
| 3 | 582.044 | 5.17 | -0.07 | 8930.65 | 1460 | 97.964 | 98.079 | 101.191 | -131.096 | 503.996 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1252.82 | 14.97 | ACRYLIC |  |
| 2 | 787.0785 | d2 | air | asphere |
| 3 | 1406.0749 | 11 | FD8 |  |
| 4 | 224.1674 | 9.24 | air |  |
| 5 | 259.5466 | 28.5 | BACD5 |  |
| 6 | -193.9218 | d6 | air |  |
| 7 | -239.8299 | 12 | BACD18 |  |
| 8 | -157.8392 | 51.18 | air |  |
| 9 | -143.168 | 8 | FC5 |  |
| 10 | 3900.0001 | d10 | air |  |
| 11 | infinity | d11 | air | stop |

Index at 546.1 nm: ACRYLIC 1.49354, FD8 1.69419, BACD5 1.59142, BACD18 1.64129, FC5 1.48914.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.5 | 5.2242E-08 | 2.1791E-12 | -7.1572E-16 | 3.7111E-19 | -7.7946E-23 | 6.041E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 582.174 | mm | 2.33 | printed | table |
| magnification_1 | magnification | position 1 | -0.02 |  | 8e-05 | printed | table |
| f_2 | focal length | position 2 | 581.997 | mm | 2.33 | printed | table |
| magnification_2 | magnification | position 2 | -0.11 |  | 0.00044 | printed | table |
| f_3 | focal length | position 3 | 582.044 | mm | 2.33 | printed | table |
| magnification_3 | magnification | position 3 | -0.07 |  | 0.00028 | printed | table |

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
