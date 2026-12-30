# Four-element projection lens for a liquid crystal panel that keeps its focus when warm, 321 mm, F/5.32-5.58, table 3

- lens: US5963375A/table-3
- source: US5963375A
- example: Table 3, in text.md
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
| 1 | 320.995 | 5.58 | -0.19 | 1865.18 | 887 | 83.388 | -33 | 460.145 |
| 2 | 320.995 | 5.32 | -0.13 | 2644.93 | 1296 | 87.481 | -52 | 460.07 |
| 3 | 320.995 | 5.32 | -0.083 | 4043.14 | 2030 | 87.563 | -67 | 460.109 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 605.1548 | 7.78851 | ACRYLIC | asphere |
| 2 | 70.9296 | 40.85381 | air | asphere |
| 3 | infinity | 0.667 | air |  |
| 4 | 124.7155 | 26.65211 | ACRYLIC | asphere |
| 5 | -144.471 | 56.15536 | air | asphere |
| 6 | -115.6453 | 5.6222 | STYRENE | asphere |
| 7 | 2804.7799 | 4.65586 | air | asphere |
| 8 | -271.492 | 12 | BACD5 |  |
| 9 | -82.8601 | d9 | air |  |
| 10 | infinity | d10 | air | stop |

Index at 546.1 nm: ACRYLIC 1.49354, STYRENE 1.59495, BACD5 1.59142.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.2973E-07 | -3.2066E-11 | -1.6426E-15 | 8.3786E-19 | 1.8877E-22 | -5.5531E-26 |
| 2 | 0 | 6.8218E-10 | -2.7966E-11 | -4.1719E-14 | -9.0336E-19 | 4.109E-21 | -1.2373E-24 |
| 4 | -1 | 2.7451E-07 | 2.5026E-11 | 2.3591E-14 | -2.0105E-18 | -1.7975E-22 | 1.3135E-24 |
| 5 | 0 | 1.7168E-07 | 6.8612E-11 | -3.1702E-15 | 6.5307E-18 | 1.3851E-21 | 9.1951E-25 |
| 6 | 0 | 1.0298E-06 | -6.3761E-10 | 1.0583E-13 | 9.3309E-17 | -5.7638E-20 | 8.7325E-24 |
| 7 | 0 | 1.0333E-06 | -5.7606E-10 | -3.5169E-15 | 2.4614E-16 | -1.5227E-19 | 3.0756E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 320.995 | mm | 1.28 | printed | table |
| magnification_1 | magnification | position 1 | -0.19 |  | 0.00076 | printed | table |
| f_2 | focal length | position 2 | 320.995 | mm | 1.28 | printed | table |
| magnification_2 | magnification | position 2 | -0.13 |  | 0.00052 | printed | table |
| f_3 | focal length | position 3 | 320.995 | mm | 1.28 | printed | table |
| magnification_3 | magnification | position 3 | -0.083 |  | 0.000332 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. All numbers are printed by the patent: distance and height of the
  object, the size of the stop and the distance of the picture.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The patent prints the shift between the two, and it follows from the table
  within 0.00 mm.
- The index of each named glass was checked with the powers of the single lenses that the patent
  prints. The conic constants, aspheric terms and stop were checked with rays on the axis and at the
  edge of the picture.
- The patent does not print the index of the plastics and of most glasses. That of ACRYLIC (1.49354)
  follows from the printed powers of the single lenses.
- Asphere of surface 4: A14 is printed as -1.3135E-24. The plus sign is right: with the minus the
  light on the axis misses the point by 25 mm, with the plus by less than 0.1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
