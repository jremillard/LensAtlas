# US6791629B2: projection television lens, 77.536 mm, F/1.23, table 2

- lens: US6791629B2/table-2
- source: US6791629B2
- example: Table 2, in text.md
- type: projection lens, television tube
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- object_field_mm: 1320.8
- wavelength_um: 0.5461
- reading: AI

## Description

Throws the picture of a television tube onto a screen from behind. One glass lens has nearly all the
power; plastic lenses with aspheric surfaces correct the picture. The last lens is coupled to the
glass of the tube by a liquid. By U.S. Precision Lens (later 3M). The lens is set for 2 screen
sizes.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are given by name or as an index. The index is that at the e line (546.1 nm), see below
  the table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 0.21 behind surface 5, as printed in the patent.
- Aperture: see the table.
- Field: object heights up to 660.4. The largest one of each position is in the table.
- Image: surface 13, sphere with the radius -350.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d8 | d12 |
|---|---|---|---|---|---|---|---|---|
| 1 | 77.536 | 1.23 | -0.1037 | 818.2 | 660.4 | 72.324 | 30.819 | -0.00040704 |
| 2 | 76.987 | 1.25 | -0.1198 | 712.57 | 571.5 | 72.601 | 31.589 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.774 | 5 | ACRYLIC | asphere |
| 2 | 56.183 | 27.79806 | air | asphere |
| 3 | infinity | -1 | air |  |
| 4 | 66.5924 | 21 | BACD5 |  |
| 5 | -171.5276 | 13.30545 | air |  |
| 6 | infinity | 4.17071 | air |  |
| 7 | -400 | 6 | ACRYLIC | asphere |
| 8 | -87.9944 | d8 | air | asphere |
| 9 | -43.0597 | 4 | ACRYLIC | asphere |
| 10 | -45 | 9 | 1.43740 | coupling liquid, 437500 in the patent |
| 11 | infinity | 14.1 | 1.56301 | glass of the tube, 563500 in the patent |
| 12 | -350 | d12 | air |  |
| 13 | -350 |  |  | image |

Index at 546.1 nm: ACRYLIC 1.49378, BACD5 1.59142.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.2265E-06 | -2.3882E-09 | -6.4006E-13 | 1.4984E-15 | -5.8274E-19 | 6.8878E-23 |
| 2 | 0 | -3.6048E-07 | -2.7724E-09 | 1.5192E-13 | 1.1811E-15 | -5.1374E-19 | 7.0884E-23 |
| 7 | 0 | -7.3999E-07 | -4.0344E-10 | 2.7663E-12 | -3.5022E-15 | 4.4633E-18 | -2.1176E-21 |
| 8 | 0 | 7.229E-07 | -6.1251E-11 | -1.3445E-14 | 3.3606E-15 | -1.8271E-18 | 3.2661E-23 |
| 9 | 0 | -4.7004E-06 | 1.7256E-08 | -3.4844E-11 | 3.7322E-14 | -1.98E-17 | 3.8942E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 77.536 | mm | 0.31 | printed | Table 2 |
| magnification_1 | magnification | position 1 | -0.1037 |  | 0.0004148 | printed | Table 2 |
| f_2 | focal length | position 2 | 76.987 | mm | 0.308 | printed | Table 2 |
| magnification_2 | magnification | position 2 | -0.1198 |  | 0.0004792 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. Its distance and height, the size of the stop and the distance of the
  picture are all printed in the patent. The heights are half the diagonal of the screen.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The patent prints the shift between the two, and it follows from the table
  within 0.012 mm.
- The patent does not say that the picture is curved. It lies on the inner face of the tube, the
  last surface, so the radius of that surface is taken. With it the picture is sharp over the whole
  field (0.01 to 0.1 mm).
- The patent prints only names or six digits for the materials. The index of each follows from the
  printed powers of the single lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
