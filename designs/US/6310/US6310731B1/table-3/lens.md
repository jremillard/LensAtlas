# Anamorphic projection lens, 12 elements, 99.1 mm, f/2

- lens: US6310731B1/table-3
- source: US6310731B1
- example: table 3 of the patent
- type: anamorphic projection lens
- elements: 12
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 99.1
- f_number: 2
- half_field_deg: 13.49
- wavelength_um: 0.4799914, 0.546074, 0.6438469
- reading: AI

## Description

A cinema projection lens that stretches the picture horizontally with cylindrical lenses, with four
more cylinder surfaces near the film, from the patent "Anastigmatic anamorphic lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Toroid: the first radius is in the YZ plane, the second in the XZ plane. "infinity" in one of them
  is a cylinder.

## System

- Object at infinity.
- Stop: not given. Use surface 12. No expected value depends on it.
- F-number 2 in both directions. The entrance pupil is an ellipse, 24.15 wide in x and 49.55 high in
  y.
- Fields, field angle in deg as (x, y): (0, 0), (12.43, 0), (0, 5.25), (12.43, 5.25).
- Wavelengths: 0.4799914, 0.546074, 0.6438469 um. The main one is 0.546074 um.
- Image: surface 23, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: infinity, x: -151.9 | 4.8 | 1.623 / 60.1 |  |
| 2 | toroid | y: infinity, x: 40 | 13 | 1.624 / 36.1 |  |
| 3 | toroid | y: infinity, x: 137.5 | 86.2 | air |  |
| 4 | sphere | infinity | 4.5 | 1.624 / 36.1 |  |
| 5 | toroid | y: infinity, x: 101.3 | 11.2 | 1.623 / 60.1 |  |
| 6 | toroid | y: infinity, x: -137.5 | 2 | air |  |
| 7 | sphere | 68.5 | 9 | 1.643 / 59.9 |  |
| 8 | sphere | -690.3 | 0.1 | air |  |
| 9 | sphere | 54.8 | 5.6 | 1.758 / 52.1 |  |
| 10 | sphere | 117 | 4 | air |  |
| 11 | sphere | -1869.5 | 13.2 | 1.652 / 33.6 |  |
| 12 | sphere | 33.4 | 8.9 | air | stop |
| 13 | sphere | -36.2 | 1.9 | 1.652 / 33.6 |  |
| 14 | sphere | 198.4 | 5.2 | air |  |
| 15 | sphere | 1488.1 | 6.4 | 1.758 / 52.1 |  |
| 16 | sphere | -49.7 | 0.4 | air |  |
| 17 | sphere | 124.8 | 5.8 | 1.622 / 63.2 |  |
| 18 | sphere | -81.6 | 17.7 | air |  |
| 19 | toroid | y: -151.9, x: infinity | 4 | 1.652 / 33.6 |  |
| 20 | toroid | y: -122, x: infinity | 23.8 | air |  |
| 21 | toroid | y: -89.9, x: infinity | 2.9 | 1.489 / 70.2 |  |
| 22 | toroid | y: 300.2, x: infinity | 17.3 | air | to the image |
| 23 | sphere | infinity |  |  | image |

Materials with two numbers are index / Abbe number at the e line (546.1 nm).

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_y | focal length in the YZ plane |  | 99.1 | mm | 0.396 | printed | table III |
| f_x | focal length in the XZ plane |  | 48.3 | mm | 0.193 | printed | table III |
| anamorphic_factor | anamorphic factor |  | 2.052 |  | 0.00821 | printed | table III |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- Surface 3 has no cylinder mark in the patent. It is taken as a cylinder like its neighbors, and
  then the printed focal lengths follow.
- The patent does not mark the stop. No expected value depends on it.
- The numbers were typed in by an AI from the patent's tables and checked by tracing rays.
- The patent does not print the field. The field angles here are a choice. No expected value depends
  on them.
- A second AI compared the numbers with the source and corrected: a missing remark
  that the field is not from the patent. The table and the other numbers agree.
- **Doubtful values** `f_y`, `f_x` (calculated 98.628 and 48.0721): both directions come out 0.5 %
  shorter than printed. Thicknesses with one decimal and indices with three explain most of it, and
  no single changed digit explains it convincingly.
