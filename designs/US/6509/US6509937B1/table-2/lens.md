# US6509937B1: projection television lens, 74.687 mm, F/1.2, table 2

- lens: US6509937B1/table-2
- source: US6509937B1
- example: Table 2, in text.md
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
- Stop: 8.17 behind surface 4, as printed in the patent.
- Aperture: see the table.
- Field: object heights up to 762. The largest one of each position is in the table.
- Image: surface 14, sphere with the radius -350.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d9 | d13 |
|---|---|---|---|---|---|---|---|---|
| 1 | 74.687 | 1.2 | -0.1074 | 770.61 | 635 | 78.687 | 25.434 | 0 |
| 2 | 75.193 | 1.19 | -0.0895 | 915.36 | 762 | 77.934 | 24.706 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.1696 | 9 | ACRYLIC | asphere |
| 2 | 72.5288 | 6.8876 | air | asphere |
| 3 | infinity | 5 | air |  |
| 4 | 95.908 | 20 | SK5 |  |
| 5 | -93.9611 | 1 | air |  |
| 6 | 161.3763 | 8 | ACRYLIC | asphere |
| 7 | 243.5344 | 8.96862 | air | asphere |
| 8 | -328.7054 | 10 | ACRYLIC | asphere |
| 9 | -96.1051 | d9 | air | asphere |
| 10 | -44.4443 | 4 | ACRYLIC | asphere |
| 11 | -45 | 11.5 | 1.44740 | coupling liquid, 447500 in the patent |
| 12 | infinity | 14.6 | 1.56301 | glass of the tube, 563500 in the patent |
| 13 | -350 | d13 | air |  |
| 14 | -350 |  |  | image |

Index at 546.1 nm: ACRYLIC 1.49378, SK5 1.59142.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.7768E-06 | -2.279E-09 | -1.2882E-13 | 3.9166E-16 | 1.9154E-19 | -1.0825E-22 |
| 2 | 0 | -2.1886E-07 | -1.8196E-09 | -1.784E-13 | 5.4008E-16 | 5.471E-19 | -3.2177E-22 |
| 6 | 0 | -5.7432E-07 | 9.1416E-10 | -1.613E-13 | -3.9323E-16 | 7.6204E-21 | 2.6195E-22 |
| 7 | 0 | -2.1947E-06 | -1.876E-10 | 7.8822E-15 | 7.4217E-17 | 9.8122E-20 | 1.2726E-22 |
| 8 | 0 | -1.1227E-06 | -1.1754E-09 | 4.2781E-12 | -3.7085E-15 | 2.8301E-18 | -1.0176E-21 |
| 9 | 0 | -9.9779E-09 | 3.5422E-09 | -5.7292E-12 | 9.4726E-15 | -6.1926E-18 | 1.5989E-21 |
| 10 | 0 | -6.3885E-06 | 1.4301E-08 | -3.0081E-11 | 3.4507E-14 | -2.0734E-17 | 4.8859E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 74.687 | mm | 0.299 | printed | Table 2 |
| magnification_1 | magnification | position 1 | -0.1074 |  | 0.0004296 | printed | Table 2 |
| f_2 | focal length | position 2 | 75.193 | mm | 0.301 | printed | Table 2 |
| magnification_2 | magnification | position 2 | -0.0895 |  | 0.000358 | printed | Table 2 |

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
