# Wide projection television lens, 67.2-67.4 mm, F/1.11, table 1

- lens: US5808804A/table-1
- source: US5808804A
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
- object_field_mm: 1638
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
- Stop: 9.8 behind surface 5, as printed in the patent.
- Aperture: see the table.
- Field: object heights up to 819. The largest one of each position is in the table.
- Image: surface 15, sphere with the radius -350.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d10 | d14 |
|---|---|---|---|---|---|---|---|---|
| 1 | 67.2199 | 1.11 | -0.0939 | 782.946 | 766 | 74.718 | 27.799 | 0 |
| 2 | 67.3558 | 1.11 | -0.0879 | 833.92 | 819 | 74.649 | 27.585 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.1674 | 8 | STYRENE | asphere |
| 2 | 287.9539 | 4.33253 | air | asphere |
| 3 | -251.5806 | 6 | ACRYLIC | asphere |
| 4 | 92.5487 | 0.5 | air | asphere |
| 5 | 97.4261 | 18.82008 | BACD18 |  |
| 6 | -97.4261 | 0.5 | air |  |
| 7 | 70.9771 | 7 | ACRYLIC | asphere |
| 8 | 80.1772 | 6.41882 | air | asphere |
| 9 | 619.8514 | 10 | ACRYLIC | asphere |
| 10 | -76.5444 | d10 | air | asphere |
| 11 | -41.643 | 4 | ACRYLIC | asphere |
| 12 | -41.3 | 7 | 1.433/50 |  |
| 13 | infinity | 14.6 | 1.566/50 |  |
| 14 | -350 | d14 | air |  |
| 15 | -350 |  |  | image |

Index at 546.1 nm: STYRENE 1.59495, ACRYLIC 1.49354, BACD18 1.64129.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.9789E-06 | -2.4325E-10 | -3.0877E-13 | 2.9847E-16 | -4.753E-20 | 3.1078E-23 |
| 2 | 0 | -1.0164E-06 | 2.6434E-09 | -3.04E-13 | 3.9136E-16 | -1.0798E-18 | 4.2216E-22 |
| 3 | 0 | 2.3741E-06 | 9.2964E-10 | -4.6692E-13 | -7.1667E-16 | -5.3326E-19 | 3.1392E-22 |
| 4 | 0 | 1.5056E-06 | -3.4513E-09 | 1.0655E-12 | -2.842E-16 | -1.9546E-19 | 2.1177E-22 |
| 7 | 0 | -4.3229E-06 | 4.3275E-09 | -5.0739E-12 | 4.1364E-16 | 5.2528E-19 | 6.4294E-22 |
| 8 | 0 | -4.0759E-06 | 5.238E-10 | -1.5152E-12 | -1.7269E-15 | 1.1311E-18 | 7.7614E-22 |
| 9 | 0 | -1.5854E-07 | 4.3268E-11 | 8.2367E-12 | -1.5075E-14 | 1.209E-17 | -3.5135E-21 |
| 10 | 0 | 1.2892E-06 | 2.0668E-09 | -2.2493E-12 | 8.5919E-15 | -7.9322E-18 | 2.2602E-21 |
| 11 | 0 | -7.9466E-06 | 1.8644E-08 | -3.6845E-11 | 4.1109E-14 | -2.3688E-17 | 5.1803E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 67.2199 | mm | 0.269 | printed | table |
| magnification_1 | magnification | position 1 | -0.0939 |  | 0.0003756 | printed | table |
| f_2 | focal length | position 2 | 67.3558 | mm | 0.269 | printed | table |
| magnification_2 | magnification | position 2 | -0.0879 |  | 0.0003516 | printed | table |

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
- The table was read by an AI from the text of the patent and traced before it was taken.
