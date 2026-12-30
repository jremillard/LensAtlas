# US6509937B1: projection television lens, 74.845 mm, F/1.2, table 5

- lens: US6509937B1/table-5
- source: US6509937B1
- example: Table 5, in text.md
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
- Stop: 7.3 behind surface 4, as printed in the patent.
- Aperture: see the table.
- Field: object heights up to 762. The largest one of each position is in the table.
- Image: surface 14, sphere with the radius -350.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d9 | d13 |
|---|---|---|---|---|---|---|---|---|
| 1 | 74.845 | 1.2 | -0.1074 | 769.62 | 635 | 77.297 | 25.667 | 0.00035122 |
| 2 | 75.304 | 1.19 | -0.0895 | 914.09 | 762 | 76.516 | 24.938 | 0.00050988 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.4053 | 9 | ACRYLIC | asphere |
| 2 | 75.4496 | 9.25786 | air | asphere |
| 3 | infinity | 5 | air |  |
| 4 | 85.5724 | 20 | SK18 |  |
| 5 | -121.4048 | 1 | air |  |
| 6 | 255.2564 | 8 | ACRYLIC | asphere |
| 7 | 283.5134 | 7.35659 | air |  |
| 8 | -487.8761 | 10 | ACRYLIC | asphere |
| 9 | -106.1456 | d9 | air | asphere |
| 10 | -47.6447 | 4 | ACRYLIC | asphere |
| 11 | -45 | 11.5 | 1.44740 | coupling liquid, 447500 in the patent |
| 12 | infinity | 14.6 | 1.56301 | glass of the tube, 563500 in the patent |
| 13 | -350 | d13 | air |  |
| 14 | -350 |  |  | image |

Index at 546.1 nm: ACRYLIC 1.49378, SK18 1.64129.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.8613E-06 | -1.8989E-09 | -2.9314E-13 | 3.1437E-16 | 2.4888E-19 | -1.1204E-22 |
| 2 | 0 | -6.8547E-07 | -1.7975E-09 | -3.5006E-14 | 3.6142E-16 | 3.8632E-19 | -1.9462E-22 |
| 6 | 0 | 3.3404E-07 | 2.3931E-10 | -6.2079E-15 | 1.5823E-17 | 3.2768E-20 | -4.1761E-24 |
| 8 | 0 | 7.1871E-07 | -4.6576E-11 | 3.6037E-12 | -4.3464E-15 | 2.5061E-18 | -7.041E-22 |
| 9 | 0 | 1.1535E-06 | 3.1888E-09 | -4.8449E-12 | 8.7456E-15 | -6.8576E-18 | 2.0314E-21 |
| 10 | 0 | -5.7576E-06 | 1.2679E-08 | -2.9154E-11 | 3.5194E-14 | -2.1932E-17 | 5.3846E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 74.845 | mm | 0.299 | printed | Table 5 |
| magnification_1 | magnification | position 1 | -0.1074 |  | 0.0004296 | printed | Table 5 |
| f_2 | focal length | position 2 | 75.304 | mm | 0.301 | printed | Table 5 |
| magnification_2 | magnification | position 2 | -0.0895 |  | 0.000358 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. Its distance and height, the size of the stop and the distance of the
  picture are all printed in the patent. The heights are half the diagonal of the screen.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The patent prints the shift between the two, and it follows from the table
  within 0.012 mm.
- Misprint: the radius of surface 13 is printed as -350.0900. The other tables and the printed power
  of this glass plate give -350.0000.
- Misprint: surface 10, the term A4 is printed as -5.7576E-96. It is taken as E-06, as in the other
  tables, and the light meets.
- The patent prints only names or six digits for the materials. The index of each follows from the
  printed powers of the single lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
