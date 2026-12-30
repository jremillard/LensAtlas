# US6509937B1: projection television lens, 74.677 mm, F/1.2, table 1

- lens: US6509937B1/table-1
- source: US6509937B1
- example: Table 1, in text.md
- type: projection lens, television tube
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- object_field_mm: 1524.0
- wavelength_um: 0.5461
- reading: AI

## Description

Throws the picture of a television tube onto a screen from behind. One glass lens has nearly all the
power; plastic lenses with aspheric surfaces correct the picture. The last lens is coupled to the
glass of the tube by a liquid. By U.S. Precision Lens (later 3M). The lens is set for 3 screen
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
- Stop: 7.32 behind surface 3, as printed in the patent.
- Aperture: see the table.
- Field: object heights up to 762. The largest one of each position is in the table.
- Image: surface 13, sphere with the radius -350.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d8 | d12 |
|---|---|---|---|---|---|---|---|---|
| 1 | 74.677 | 1.2 | -0.1074 | 770.45 | 635 | 78.027 | 26.612 | 0 |
| 2 | 75.211 | 1.19 | -0.0895 | 915.5 | 762 | 77.316 | 25.831 | 0 |
| 3 | 74.415 | 1.21 | -0.1167 | 712.18 | 584.2 | 77.925 | 27 | -0.025179 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.617 | 9 | ACRYLIC | asphere |
| 2 | 74.6737 | 13.24561 | air | asphere |
| 3 | 102.673 | 19 | SK18 |  |
| 4 | -102.673 | 2.49646 | air |  |
| 5 | 213.9182 | 9 | ACRYLIC | asphere |
| 6 | 238.4175 | 8.79245 | air | asphere |
| 7 | -600.3131 | 8 | ACRYLIC | asphere |
| 8 | -99.9159 | d8 | air | asphere |
| 9 | -43.6553 | 2.8 | ACRYLIC | asphere |
| 10 | -42.8 | 11.5 | 1.43703 | coupling liquid, 437761 in the patent |
| 11 | infinity | 14.1 | 1.56231 | glass of the tube, 562979 in the patent |
| 12 | -350 | d12 | air |  |
| 13 | -350 |  |  | image |

Index at 546.1 nm: ACRYLIC 1.49378, SK18 1.64127.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.5145E-06 | -2.0811E-09 | -1.9064E-13 | 3.8499E-16 | 1.6854E-19 | -9.5812E-23 |
| 2 | 0 | 2.7224E-08 | -1.7048E-09 | -1.2566E-13 | 4.3077E-16 | 5.0326E-19 | -2.7442E-22 |
| 5 | 0 | -5.2359E-07 | 9.4403E-10 | -2.7339E-14 | -4.1308E-16 | -4.535E-20 | 2.699E-22 |
| 6 | 0 | -2.3663E-06 | -1.593E-10 | -3.1503E-14 | -2.5184E-17 | 1.3552E-19 | 1.547E-22 |
| 7 | 0 | -1.3635E-06 | -1.7295E-09 | 4.4646E-12 | -3.5118E-15 | 2.812E-18 | -1.0821E-21 |
| 8 | 0 | 3.2121E-08 | 3.1334E-09 | -5.4024E-12 | 9.7413E-15 | -6.2576E-18 | 1.4586E-21 |
| 9 | 0 | -5.3306E-06 | 1.375E-08 | -2.9334E-11 | 3.4052E-14 | -2.0536E-17 | 4.8963E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 74.677 | mm | 0.299 | printed | Table 1 |
| magnification_1 | magnification | position 1 | -0.1074 |  | 0.0004296 | printed | Table 1 |
| f_2 | focal length | position 2 | 75.211 | mm | 0.301 | printed | Table 1 |
| magnification_2 | magnification | position 2 | -0.0895 |  | 0.000358 | printed | Table 1 |
| f_3 | focal length | position 3 | 74.415 | mm | 0.298 | printed | Table 1 |
| magnification_3 | magnification | position 3 | -0.1167 |  | 0.0004668 | printed | Table 1 |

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
