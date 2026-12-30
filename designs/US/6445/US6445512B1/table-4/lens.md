# Projection television lens with better contrast, 49.6 mm, F/1.05, table 4

- lens: US6445512B1/table-4
- source: US6445512B1
- example: Table 4, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere, conic
- materials: glass names
- configurations: 1
- object: finite
- focal_length_mm: 49.5523
- f_number: 1.05
- magnification: -0.0526
- object_field_mm: 1220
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

- Object at a distance of 993.533 from surface 1.
- Stop: surface 6.
- Aperture: 50.182 mm diameter at the stop.
- Field: object heights up to 610.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2676.2499 | 8 | ACRYLIC | asphere |
| 2 | -52.7129 | 12.04758 | air | asphere |
| 3 | infinity | 1.42639 | air |  |
| 4 | 560.8589 | 4.4 | STYRENE | asphere |
| 5 | 34.1346 | 0.88 | air | asphere |
| 6 | 56.0863 | 15 | SK18A | stop |
| 7 | -56.0863 | 0.5 | air |  |
| 8 | 32.7444 | 8 | ACRYLIC | asphere |
| 9 | 40.8753 | 1.24197 | air | asphere |
| 10 | infinity | 2 | air |  |
| 11 | -900.0738 | 6 | ACRYLIC | asphere |
| 12 | -55.287 | 16.97013 | air | asphere |
| 13 | -24.3908 | 3 | ACRYLIC | asphere |
| 14 | -27 | 10 | 1.432/50 |  |
| 15 | infinity | 2 | FDS9 |  |
| 16 | infinity | -0.00011 | air |  |

Index at 546.1 nm: ACRYLIC 1.49354, STYRENE 1.59495, SK18A 1.64128, FDS9 1.85513.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -4.8632E-06 | 1.2763E-09 | 3.438E-12 | -6.1097E-15 | 4.2936E-18 | -1.1331E-21 |
| 2 | -6.1972 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 1.1839E-06 | -4.2905E-09 | -1.9417E-11 | 2.8597E-14 | -6.6246E-18 | -3.4765E-21 |
| 5 | 0 | -1.2812E-05 | 5.5247E-09 | 2.6914E-12 | -4.3688E-14 | 8.9033E-17 | -5.3343E-20 |
| 8 | 0 | -1.9297E-05 | 1.2974E-08 | -6.1575E-11 | 3.9989E-14 | 1.6017E-16 | -1.6699E-19 |
| 9 | 0 | -1.807E-05 | -2.077E-08 | 1.2949E-11 | 1.8452E-14 | 6.6601E-17 | -1.0037E-19 |
| 11 | 0 | 9.8735E-07 | 5.2566E-09 | 9.4191E-11 | -3.0032E-13 | 5.0136E-16 | -5.025E-19 |
| 12 | 0 | 4.1978E-06 | 2.7997E-08 | -9.033E-11 | 5.7192E-13 | -1.3969E-15 | 9.4989E-19 |
| 13 | 0 | -1.4926E-05 | 8.6673E-08 | -4.6562E-10 | 1.5639E-12 | -2.7407E-15 | 2.0333E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 49.5523 | mm | 0.198 | printed | table |
| magnification | magnification |  | -0.0526 |  | 0.0002104 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. All numbers are printed by the patent: distance and height of the
  object, the size of the stop and the distance of the picture.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The paraxial focus is -0.50 mm behind it.
- The index of each named glass was checked with the powers of the single lenses that the patent
  prints. The conic constants, aspheric terms and stop were checked with rays on the axis and at the
  edge of the picture.
- The patent does not print the index of the plastics and of most glasses. That of ACRYLIC (1.49354)
  follows from the printed powers of the single lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
