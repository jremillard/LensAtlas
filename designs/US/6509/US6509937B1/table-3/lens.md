# US6509937B1: projection television lens, 76.401 mm, F/1.22, table 3

- lens: US6509937B1/table-3
- source: US6509937B1
- example: Table 3, in text.md
- type: projection lens, television tube
- elements: 5
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 2
- object: finite
- object_field_mm: 1346.2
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
- Stop: 14.04 behind surface 5, as printed in the patent.
- Aperture: see the table.
- Field: object heights up to 673.1. The largest one of each position is in the table.
- Image: surface 14, sphere with the radius -350.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d9 | d13 |
|---|---|---|---|---|---|---|---|---|
| 1 | 76.401 | 1.22 | -0.1167 | 730.73 | 584.2 | 77.465 | 25.213 | 0.0001964 |
| 2 | 76.923 | 1.21 | -0.1013 | 835.72 | 673.1 | 77.557 | 24.544 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.245 | 9 | ACRYLIC | asphere |
| 2 | 75.2381 | 12.14395 | air | asphere |
| 3 | -464.1651 | 10 | ACRYLIC | asphere |
| 4 | -253.4752 | 1 | air | asphere |
| 5 | 63.6187 | 22 | SK5 |  |
| 6 | -203.9104 | 11.33472 | air |  |
| 7 | infinity | 5.4 | air |  |
| 8 | -534.2289 | 10 | ACRYLIC | asphere |
| 9 | -99.9266 | d9 | air | asphere |
| 10 | -40.042 | 4 | ACRYLIC | asphere |
| 11 | -45 | 9 | 1.43200 | coupling liquid, 432670 in the patent |
| 12 | infinity | 14.1 | 1.56199 | glass of the tube, 562722 in the patent |
| 13 | -350 | d13 | air |  |
| 14 | -350 |  |  | image |

Index at 546.1 nm: ACRYLIC 1.49378, SK5 1.59142.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.3429E-06 | -6.4068E-10 | -4.1106E-13 | 7.8921E-17 | 1.305E-19 | -3.6454E-23 |
| 2 | 0.41383 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0 | 1.1907E-06 | 9.3962E-10 | -3.4688E-13 | 2.0027E-17 | 8.3473E-20 | -5.7693E-23 |
| 4 | 0 | 3.0126E-07 | 2.0676E-10 | -3.6864E-13 | 5.5455E-18 | 2.1647E-19 | -9.3742E-23 |
| 8 | 0 | -3.7448E-07 | -1.992E-09 | 5.164E-12 | -5.3193E-15 | 3.4478E-18 | -1.0395E-21 |
| 9 | 0 | 2.1319E-07 | 2.7527E-09 | -5.2754E-12 | 8.8287E-15 | -5.9966E-18 | 1.7092E-21 |
| 10 | 0 | -4.5889E-06 | 1.6253E-08 | -3.1557E-11 | 3.6166E-14 | -2.2102E-17 | 5.6074E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76.401 | mm | 0.306 | printed | Table 3 |
| magnification_1 | magnification | position 1 | -0.1167 |  | 0.0004668 | printed | Table 3 |
| f_2 | focal length | position 2 | 76.923 | mm | 0.308 | printed | Table 3 |
| magnification_2 | magnification | position 2 | -0.1013 |  | 0.0004052 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. Its distance and height, the size of the stop and the distance of the
  picture are all printed in the patent. The heights are half the diagonal of the screen.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The patent prints the shift between the two, and it follows from the table
  within 0.012 mm.
- Misprint: the thickness of surface 10 is printed as 4.90000. With 4.0 the printed power of this
  lens (-0.00099632) and the printed length of the whole follow; table 4 has the same lens with
  4.00000.
- Misprint: surface 1, the term A6 is printed as -6.4068E-09. With E-10, as in table 4, the light
  meets; with E-09 it does not pass the lens.
- Misprint: surface 4, the term A6 is printed as 2.9676E-10. With 2.0676E-10 the greatest depth of
  the surface is the printed 2.501 mm (table 9 of the patent; 2.214 as printed), and the blur on the
  axis shrinks from 0.51 to 0.05 mm.
- The patent prints only names or six digits for the materials. The index of each follows from the
  printed powers of the single lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
