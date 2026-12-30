# Wide projection television lens, 71.7-72.1 mm, F/1.07, table 2

- lens: US5808804A/table-2
- source: US5808804A
- example: Table 2, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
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

A wide and bright lens for a projection television with three cathode ray tubes. One such lens
stands in front of each tube. It is coupled to the tube by a liquid. The weak negative second lens
lifts the contrast of sagittal lines at the edge. By U.S. Precision Lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are given by name, or as index / Abbe number. The index is that at the e line (546.1
  nm), see below the table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 19.47 behind surface 5, as printed in the patent.
- Aperture: see the table.
- Field: object heights up to 762. The largest one of each position is in the table.
- Image: surface 15, sphere with the radius -350.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d10 | d14 |
|---|---|---|---|---|---|---|---|---|
| 1 | 71.6673 | 1.07 | -0.1007 | 780.554 | 635 | 83.007 | 27.464 | 0 |
| 2 | 72.0681 | 1.07 | -0.0839 | 927.797 | 762 | 80.908 | 26.695 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.3465 | 9 | ACRYLIC | asphere |
| 2 | 474.9761 | 4.93123 | air | asphere |
| 3 | -269.6862 | 6 | ACRYLIC | asphere |
| 4 | 103.2843 | 1 | air | asphere |
| 5 | 110.1982 | 20 | SK18 |  |
| 6 | -110.1982 | 0.5 | air |  |
| 7 | 57.8185 | 10 | ACRYLIC | asphere |
| 8 | 77.125 | 7.2511 | air | asphere |
| 9 | -637.2479 | 10.6 | ACRYLIC | asphere |
| 10 | -87.0581 | d10 | air | asphere |
| 11 | -48.8683 | 4 | ACRYLIC | asphere |
| 12 | -44 | 7 | 1.423/50 |  |
| 13 | infinity | 14.1 | 1.566/50 |  |
| 14 | -350 | d14 | air |  |
| 15 | -350 |  |  | image |

Index at 546.1 nm: ACRYLIC 1.49354, SK18 1.64128.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.8922E-06 | -1.0647E-09 | 2.4696E-13 | 1.4106E-16 | 1.9463E-20 | -2.0344E-23 |
| 2 | 0 | -1.0816E-06 | 1.9321E-09 | -4.9693E-13 | 3.882E-16 | -4.856E-19 | 1.631E-22 |
| 3 | 0 | 2.2295E-06 | 5.0884E-10 | -6.0202E-14 | -4.5888E-16 | -2.9544E-19 | 1.8794E-22 |
| 4 | 0 | 5.6595E-07 | -1.8272E-09 | 1.6732E-13 | 1.5329E-17 | -3.956E-21 | 1.7123E-23 |
| 7 | 0 | -1.5032E-06 | 9.085E-10 | -2.6234E-12 | 3.0813E-16 | 2.7131E-19 | 3.3196E-22 |
| 8 | 0 | -1.3761E-06 | -6.4372E-10 | -9.191E-13 | -1.0402E-15 | 7.8305E-19 | 5.3585E-22 |
| 9 | 0 | 2.3662E-07 | 1.1168E-09 | 4.8664E-12 | -5.521E-15 | 2.7719E-18 | -5.4088E-22 |
| 10 | 0 | 2.2145E-06 | 1.9525E-09 | -2.2516E-12 | 1.1537E-14 | -1.0936E-17 | 3.1154E-21 |
| 11 | 0 | -5.4861E-06 | 8.9889E-09 | -2.0404E-11 | 2.4235E-14 | -1.4368E-17 | 3.0415E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.6673 | mm | 0.287 | printed | table |
| magnification_1 | magnification | position 1 | -0.1007 |  | 0.0004028 | printed | table |
| f_2 | focal length | position 2 | 72.0681 | mm | 0.288 | printed | table |
| magnification_2 | magnification | position 2 | -0.0839 |  | 0.0003356 | printed | table |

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
