# US6509937B1: projection television lens, 74.891 mm, F/1.2, table 6

- lens: US6509937B1/table-6
- source: US6509937B1
- example: Table 6, in text.md
- type: projection lens, television tube
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- object_field_mm: 1524.0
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
- Stop: 9.04 behind surface 5, as printed in the patent.
- Aperture: see the table.
- Field: object heights up to 762. The largest one of each position is in the table.
- Image: surface 14, sphere with the radius -350.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d9 | d13 |
|---|---|---|---|---|---|---|---|---|
| 1 | 74.891 | 1.2 | -0.1074 | 767.1 | 635 | 78.234 | 25.585 | 0.00066015 |
| 2 | 75.327 | 1.19 | -0.0895 | 911.38 | 762 | 77.48 | 24.87 | 0.00058743 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.0801 | 9 | ACRYLIC | asphere |
| 2 | 83.3993 | 8.14818 | air | asphere |
| 3 | -136.9181 | 9 | ACRYLIC |  |
| 4 | -158.808 | 0.5 | air | asphere |
| 5 | 82.2227 | 20 | SK18 |  |
| 6 | -123.0197 | 15.47255 | air |  |
| 7 | infinity | 0.1 | air |  |
| 8 | -481.6406 | 10 | ACRYLIC | asphere |
| 9 | -106.7392 | d9 | air | asphere |
| 10 | -48.7618 | 4 | ACRYLIC | asphere |
| 11 | -45 | 11.5 | 1.44740 | coupling liquid, 447500 in the patent |
| 12 | infinity | 14.6 | 1.56301 | glass of the tube, 563500 in the patent |
| 13 | -350 | d13 | air |  |
| 14 | -350 |  |  | image |

Index at 546.1 nm: ACRYLIC 1.49378, SK18 1.64130.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.9013E-06 | -1.9154E-09 | -3.1595E-13 | 3.095E-16 | 2.521E-19 | -1.0997E-22 |
| 2 | 0 | -8.7994E-07 | -1.8549E-09 | -4.8964E-14 | 3.44E-16 | 3.7063E-19 | -2.0328E-22 |
| 4 | 0 | -2.7435E-08 | 4.3221E-11 | 1.1169E-14 | -8.4E-18 | 1.8572E-22 | 1.4409E-23 |
| 8 | 0 | 3.5888E-07 | -1.0615E-10 | 3.6373E-12 | -4.2898E-15 | 2.5944E-18 | -5.8481E-22 |
| 9 | 0 | 5.012E-07 | 3.0579E-09 | -4.8933E-12 | 8.6057E-15 | -6.9121E-18 | 2.2734E-21 |
| 10 | 0 | -5.9421E-06 | 1.2691E-08 | -2.9059E-11 | 3.5316E-14 | -2.1902E-17 | 5.2194E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 74.891 | mm | 0.3 | printed | Table 6 |
| magnification_1 | magnification | position 1 | -0.1074 |  | 0.0004296 | printed | Table 6 |
| f_2 | focal length | position 2 | 75.327 | mm | 0.301 | printed | Table 6 |
| magnification_2 | magnification | position 2 | -0.0895 |  | 0.000358 | printed | Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. Its distance and height, the size of the stop and the distance of the
  picture are all printed in the patent. The heights are half the diagonal of the screen.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The patent prints the shift between the two, and it follows from the table
  within 0.012 mm.
- The patent prints only names or six digits for the materials. The index of each follows from the
  printed powers of the single lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
