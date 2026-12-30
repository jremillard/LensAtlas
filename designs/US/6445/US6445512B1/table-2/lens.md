# Projection television lens with better contrast, 88.8-89.1 mm, F/1.23-1.24, table 2

- lens: US6445512B1/table-2
- source: US6445512B1
- example: Table 2, in text.md
- type: projection lens
- elements: 8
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

A wide and bright lens for a projection television with cathode ray tubes. It is coupled to the tube
by a liquid. The second lens of styrene corrects part of the color. By U.S. Precision Lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are given by name, or as index / Abbe number. The index is that at the e line (546.1
  nm), see below the table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 33.26 behind surface 6, as printed in the patent.
- Aperture: see the table.
- Field: object heights up to 762. The largest one of each position is in the table.
- Image: surface 17, sphere with the radius -350.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d12 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 89.093 | 1.23 | -0.0934 | 1036.1 | 762 | 85.534 | 37.414 | 0.028 |
| 2 | 88.843 | 1.24 | -0.1005 | 966.29 | 698.5 | 85.69 | 37.819 | 0.015 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 335.2195 | 11 | ACRYLIC | asphere |
| 2 | -281.5686 | 13.01901 | air | asphere |
| 3 | infinity | 2.59344 | air |  |
| 4 | 253.0301 | 8 | STYRENE | asphere |
| 5 | 68.2415 | 1.55607 | air | asphere |
| 6 | 97.9238 | 23.5 | SK5 |  |
| 7 | -97.9238 | 0.43224 | air |  |
| 8 | 68.7895 | 10 | ACRYLIC | asphere |
| 9 | 88.5713 | 7.32837 | air | asphere |
| 10 | infinity | 6.91585 | air |  |
| 11 | -4092.038 | 9 | ACRYLIC | asphere |
| 12 | -128.8796 | d12 | air | asphere |
| 13 | -53.3113 | 4 | ACRYLIC | asphere |
| 14 | -55 | 9 | 1.4374/50 |  |
| 15 | infinity | 14.1 | 1.563/50 |  |
| 16 | -350 | d16 | air |  |
| 17 | -350 |  |  | image |

Index at 546.1 nm: ACRYLIC 1.49354, STYRENE 1.59495, SK5 1.59142.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.1613E-06 | 4.5735E-11 | 7.0597E-14 | -2.6441E-17 | 4.8355E-21 | -4.1038E-25 |
| 2 | -5.5055 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | -5.9817E-07 | 3.0494E-11 | -4.0537E-13 | 1.4208E-16 | 1.2703E-20 | -7.4163E-24 |
| 5 | 0 | -1.6454E-06 | 1.0131E-10 | 3.0313E-14 | -1.7207E-16 | 1.4227E-19 | -2.9171E-23 |
| 8 | 0 | -2.3665E-06 | 3.8275E-10 | -8.2617E-13 | 1.344E-16 | 1.9749E-19 | -4.7339E-23 |
| 9 | 0 | -2.5734E-06 | -1.0864E-09 | 1.9629E-13 | 4.9055E-17 | 7.0842E-20 | -1.9655E-23 |
| 11 | 0 | 1.3602E-06 | 7.6108E-10 | 1.4933E-12 | -1.4939E-15 | 6.8027E-19 | -1.7042E-22 |
| 12 | 0 | 2.0592E-06 | 2.4475E-09 | -1.5705E-12 | 2.7816E-15 | -1.7939E-18 | 3.1821E-22 |
| 13 | 0 | -3.5626E-06 | 7.6203E-09 | -9.8331E-12 | 6.9844E-15 | -2.5972E-18 | 4.0852E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 89.093 | mm | 0.356 | printed | table |
| magnification_1 | magnification | position 1 | -0.0934 |  | 0.0003736 | printed | table |
| f_2 | focal length | position 2 | 88.843 | mm | 0.355 | printed | table |
| magnification_2 | magnification | position 2 | -0.1005 |  | 0.000402 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. All numbers are printed by the patent: distance and height of the
  object, the size of the stop and the distance of the picture.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The patent prints the shift between the two, and it follows from the table
  within 0.03 mm.
- The index of each named glass was checked with the powers of the single lenses that the patent
  prints. The conic constants, aspheric terms and stop were checked with rays on the axis and at the
  edge of the picture.
- The patent does not print the index of the plastics and of most glasses. That of ACRYLIC (1.49354)
  follows from the printed powers of the single lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
