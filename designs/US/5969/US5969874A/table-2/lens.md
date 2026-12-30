# Long projection lens for a liquid crystal or mirror panel, 514-515 mm, F/5.75, table 2

- lens: US5969874A/table-2
- source: US5969874A
- example: Table 2, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 2
- object: finite
- focal_length_mm: see the table
- f_number: see the table
- magnification: see the table
- object_field_mm: 3370.6
- wavelength_um: 0.5461
- reading: AI

## Description

A long lens for projecting the picture of a liquid crystal or micromirror panel from far away. It
has three groups and few elements, with one aspheric plastic lens or more in the first group. By
U.S. Precision Lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are given by name, or as index / Abbe number. The index is that at the e line (546.1
  nm), see below the table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Aperture: see the table.
- Field: object heights up to 1685.3. The largest one of each position is in the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d4 | d11 |
|---|---|---|---|---|---|---|---|---|
| 1 | 513.555 | 5.75 | -0.19 | 3406.72 | 887 | 72.135 | 23.039 | 317.28 |
| 2 | 515.056 | 5.75 | -0.1 | 5864.56 | 1685.3 | 63.368 | 18.696 | 272.413 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126.8687 | 33 | ACRYLIC | asphere |
| 2 | 548.1152 | 20.29232 | air | asphere |
| 3 | -369.9293 | 13.2 | STYRENE |  |
| 4 | 233.1603 | d4 | air | asphere |
| 5 | 184.6235 | 27.5 | BK7 |  |
| 6 | -279.5319 | 63.63133 | air |  |
| 7 | infinity | 45.11486 | air | stop |
| 8 | -78.9788 | 5.5 | SK18 |  |
| 9 | -396.7956 | 0.55 | air |  |
| 10 | 4927.7431 | 11 | F2 |  |
| 11 | -210.3431 | d11 | air |  |

Index at 546.1 nm: ACRYLIC 1.49354, STYRENE 1.59495, BK7 1.51872, SK18 1.64128, F2 1.62408.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.0991E-08 | 2.0041E-12 | -1.9651E-16 | -4.5534E-20 | -2.6881E-24 | 1.0855E-27 |
| 2 | 0 | 1.3196E-09 | 1.6297E-11 | -3.5632E-15 | 4.6548E-19 | -2.9665E-23 | 2.1789E-27 |
| 4 | 0 | -4.6012E-08 | -6.3344E-12 | 1.4385E-15 | -8.897E-20 | -3.9446E-23 | 4.4942E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 513.555 | mm | 2.05 | printed | table |
| magnification_1 | magnification | position 1 | -0.19 |  | 0.00076 | printed | table |
| f_2 | focal length | position 2 | 515.056 | mm | 2.06 | printed | table |
| magnification_2 | magnification | position 2 | -0.1 |  | 0.0004 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. All numbers are printed by the patent: distance and height of the
  object, the size of the stop and the distance of the picture.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The patent prints the shift between the two, and it follows from the table
  within 0.61 mm.
- The index of each named glass was checked with the powers of the single lenses that the patent
  prints. The conic constants, aspheric terms and stop were checked with rays on the axis and at the
  edge of the picture.
- The patent does not print the index of the plastics and of most glasses. That of ACRYLIC (1.49354)
  follows from the printed powers of the single lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
