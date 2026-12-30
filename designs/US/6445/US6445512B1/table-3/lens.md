# Projection television lens with better contrast, 76.9-77.3 mm, F/1.2-1.21, table 3

- lens: US6445512B1/table-3
- source: US6445512B1
- example: Table 3, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere, conic
- materials: glass names
- configurations: 2
- object: finite
- focal_length_mm: see the table
- f_number: see the table
- magnification: see the table
- object_field_mm: 1600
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
- Stop: 31.59 behind surface 5, as printed in the patent.
- Aperture: see the table.
- Field: object heights up to 800. The largest one of each position is in the table.
- Image: surface 15, sphere with the radius -350.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d10 | d14 |
|---|---|---|---|---|---|---|---|---|
| 1 | 77.294 | 1.2 | -0.0855 | 982.2 | 800 | 79.326 | 28.031 | 0 |
| 2 | 76.872 | 1.21 | -0.098 | 862.69 | 698.5 | 79.016 | 28.567 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 183.8607 | 10 | ACRYLIC | asphere |
| 2 | -334.6885 | 8.91596 | air | asphere |
| 3 | -404.065 | 7 | STYRENE | asphere |
| 4 | 109.3349 | 1.3 | air | asphere |
| 5 | 99.3167 | 21 | SK18 |  |
| 6 | -99.3167 | 0.5 | air |  |
| 7 | 59.7183 | 9 | ACRYLIC | asphere |
| 8 | 77.4899 | 12.5581 | air | asphere |
| 9 | 429.278 | 9 | ACRYLIC | asphere |
| 10 | -123.5628 | d10 | air | asphere |
| 11 | -40.042 | 4 | ACRYLIC | asphere |
| 12 | -45 | 9 | 1.432/50 |  |
| 13 | infinity | 14.1 | 1.562/50 |  |
| 14 | -350 | d14 | air |  |
| 15 | -350 |  |  | image |

Index at 546.1 nm: ACRYLIC 1.49354, STYRENE 1.59495, SK18 1.64128.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.5279E-06 | -2.5091E-10 | 3.1049E-13 | -5.1932E-17 | 3.9878E-22 | -3.2253E-25 |
| 2 | -210.39 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0 | -2.4488E-07 | -2.6319E-10 | -8.7145E-13 | 4.8158E-16 | -3.5438E-20 | -6.9851E-24 |
| 4 | 0 | -2.4369E-06 | 4.0362E-10 | 1.377E-13 | -4.0433E-16 | 3.7989E-19 | -9.0044E-23 |
| 7 | 0 | -4.2376E-06 | 7.3887E-10 | -1.9975E-12 | 6.4526E-16 | 9.629E-19 | -5.5629E-22 |
| 8 | 0 | -4.0474E-06 | -1.6877E-09 | 7.4813E-15 | 7.4285E-16 | 2.3295E-19 | -3.2497E-22 |
| 9 | 0 | 2.2387E-07 | -2.4544E-10 | 3.8443E-12 | -4.9023E-15 | 4.3072E-18 | -1.639E-21 |
| 10 | 0 | 9.733E-07 | 4.9031E-09 | -7.6044E-12 | 1.0596E-14 | -5.7514E-18 | 8.8474E-22 |
| 11 | 0 | -4.5889E-06 | 1.6253E-08 | -3.1557E-11 | 3.6166E-14 | -2.2102E-17 | 5.6074E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 77.294 | mm | 0.309 | printed | table |
| magnification_1 | magnification | position 1 | -0.0855 |  | 0.000342 | printed | table |
| f_2 | focal length | position 2 | 76.872 | mm | 0.307 | printed | table |
| magnification_2 | magnification | position 2 | -0.098 |  | 0.000392 | printed | table |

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
