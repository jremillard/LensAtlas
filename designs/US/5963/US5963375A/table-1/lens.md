# Four-element projection lens for a liquid crystal panel that keeps its focus when warm, 285 mm, F/5.32-5.75, table 1

- lens: US5963375A/table-1
- source: US5963375A
- example: Table 1, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 3
- object: finite
- focal_length_mm: see the table
- f_number: see the table
- magnification: see the table
- object_field_mm: 4060
- wavelength_um: 0.5461
- reading: AI

## Description

A lens that enlarges a big liquid crystal panel with only four elements. Three are of plastic. Their
powers are chosen so that the focus does not move when the lens gets warm. By U.S. Precision Lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are given by name, or as index / Abbe number. The index is that at the e line (546.1
  nm), see below the table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- Aperture: see the table.
- Field: object heights up to 2030. The largest one of each position is in the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d9 | d10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 284.718 | 5.75 | -0.19 | 1672.75 | 887 | 59.686 | 28.953 | 340.002 |
| 2 | 284.718 | 5.5 | -0.13 | 2364.38 | 1296 | 62.406 | 12.154 | 339.981 |
| 3 | 284.718 | 5.32 | -0.083 | 3604.58 | 2030 | 64.548 | -1.15 | 339.999 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 258.916 | 6.07 | ACRYLIC | asphere |
| 2 | 56.6977 | 33.17298 | air | asphere |
| 3 | 76.3417 | 30 | ACRYLIC | asphere |
| 4 | -148.4735 | 12 | air | asphere |
| 5 | infinity | 17.6317 | air |  |
| 6 | -77.4 | 4.38 | STYRENE | asphere |
| 7 | 1611.626 | 5.21125 | air | asphere |
| 8 | -162.8412 | 10 | BACD18 |  |
| 9 | -64.7685 | d9 | air |  |
| 10 | infinity | d10 | air | stop |

Index at 546.1 nm: ACRYLIC 1.49354, STYRENE 1.59495, BACD18 1.64129.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.6393E-07 | -1.1784E-11 | -1.3099E-14 | 2.2801E-18 | 4.4042E-22 | -9.4946E-26 |
| 2 | 0 | -7.8185E-08 | -5.958E-11 | 5.902E-15 | -7.3477E-17 | 2.5485E-20 | -5.4606E-24 |
| 3 | -1 | 6.0354E-07 | 1.3211E-10 | -2.7169E-15 | 8.6146E-18 | -4.2816E-22 | 1.538E-24 |
| 4 | 0 | 1.7471E-07 | 1.496E-10 | -2.8015E-14 | 1.6531E-17 | 5.4072E-21 | -2.6405E-24 |
| 6 | 0 | 2.7107E-07 | -6.2968E-10 | 1.1631E-13 | -1.3853E-16 | 3.0894E-19 | -1.775E-22 |
| 7 | 0 | 6.5144E-07 | -3.7034E-10 | -4.3124E-13 | 9.3495E-16 | -5.5753E-19 | 1.0636E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 284.718 | mm | 1.14 | printed | table |
| magnification_1 | magnification | position 1 | -0.19 |  | 0.00076 | printed | table |
| f_2 | focal length | position 2 | 284.718 | mm | 1.14 | printed | table |
| magnification_2 | magnification | position 2 | -0.13 |  | 0.00052 | printed | table |
| f_3 | focal length | position 3 | 284.718 | mm | 1.14 | printed | table |
| magnification_3 | magnification | position 3 | -0.083 |  | 0.000332 | printed | table |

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
