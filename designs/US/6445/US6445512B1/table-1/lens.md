# Projection television lens with better contrast, 101-102 mm, F/1.23-1.25, table 1

- lens: US6445512B1/table-1
- source: US6445512B1
- example: Table 1, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 2
- object: finite
- focal_length_mm: see the table
- f_number: see the table
- magnification: see the table
- object_field_mm: 2016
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
- Stop: surface 9.
- Aperture: see the table.
- Field: object heights up to 1008. The largest one of each position is in the table.
- Image: surface 17, sphere with the radius -600.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d12 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 102.31 | 1.23 | -0.0931 | 1209.6 | 1008 | 92.49 | 45.53 | 0.009 |
| 2 | 101.37 | 1.25 | -0.1112 | 1021.6 | 851 | 92.395 | 46.724 | -0.001 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 252.8463 | 12 | ACRYLIC | asphere |
| 2 | -409.4738 | 9.99443 | air | asphere |
| 3 | infinity | 5.89278 | air |  |
| 4 | 626.2584 | 8.8 | STYRENE | asphere |
| 5 | 90.3502 | 2.1 | air | asphere |
| 6 | 136.2313 | 23 | BACD5 |  |
| 7 | -136.2313 | 1 | air |  |
| 8 | 73.4121 | 13 | ACRYLIC | asphere |
| 9 | 122.0014 | 6.65119 | air | stop, asphere |
| 10 | infinity | 5.9 | air |  |
| 11 | 1027.6169 | 10.5 | ACRYLIC | asphere |
| 12 | -159.0282 | d12 | air | asphere |
| 13 | -53.0869 | 5.3 | ACRYLIC | asphere |
| 14 | -56 | 12 | 1.43/50 |  |
| 15 | infinity | 14.8 | 1.565/50 |  |
| 16 | -600 | d16 | air |  |
| 17 | -599.9999 |  |  | image |

Index at 546.1 nm: ACRYLIC 1.49354, STYRENE 1.59495, BACD5 1.59142.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.5195E-07 | -1.0713E-10 | 3.1479E-14 | -5.7484E-18 | 6.1604E-22 | -8.9173E-26 |
| 2 | -193.98 | 1.1325E-07 | -7.2072E-11 | -8.3839E-15 | -1.2759E-20 | -8.5801E-22 | 1.6785E-25 |
| 4 | 0 | -2.8412E-07 | -3.4636E-11 | -1.0778E-13 | 3.5508E-17 | -8.3433E-21 | 1.5423E-24 |
| 5 | 0 | -1.4043E-06 | 1.89E-10 | 2.8916E-15 | -3.9504E-17 | 1.8623E-20 | -1.9552E-24 |
| 8 | 0 | -1.3276E-06 | 2.2532E-10 | -3.7469E-13 | 6.8848E-17 | 6.1456E-20 | -2.0995E-23 |
| 9 | 0 | -1.1185E-06 | -5.9118E-10 | -3.0478E-14 | 7.588E-17 | 1.5753E-20 | -1.0854E-23 |
| 11 | 0 | 9.1156E-07 | 1.7192E-10 | 7.061E-13 | -5.3712E-16 | 1.8891E-19 | -3.5346E-23 |
| 12 | 0 | 1.153E-06 | 1.5285E-09 | -8.8458E-13 | 9.0388E-16 | -4.261E-19 | 5.8397E-23 |
| 13 | 0 | -1.7092E-06 | 2.6669E-09 | -3.0629E-12 | 2.0327E-15 | -6.9802E-19 | 9.9679E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.31 | mm | 0.409 | printed | table |
| magnification_1 | magnification | position 1 | -0.0931 |  | 0.0003724 | printed | table |
| f_2 | focal length | position 2 | 101.37 | mm | 0.405 | printed | table |
| magnification_2 | magnification | position 2 | -0.1112 |  | 0.0004448 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. All numbers are printed by the patent: distance and height of the
  object, the size of the stop and the distance of the picture.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The patent prints the shift between the two, and it follows from the table
  within 0.04 mm.
- The index of each named glass was checked with the powers of the single lenses that the patent
  prints. The conic constants, aspheric terms and stop were checked with rays on the axis and at the
  edge of the picture.
- The patent does not print the index of the plastics and of most glasses. That of ACRYLIC (1.49354)
  follows from the printed powers of the single lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
