# US6791629B2: projection television lens, 66.686 mm, F/1.25, table 4

- lens: US6791629B2/table-4
- source: US6791629B2
- example: Table 4, in text.md
- type: projection lens, television tube
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- object_field_mm: 1092.2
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
- Stop: 16.5 behind surface 4, as printed in the patent.
- Aperture: see the table.
- Field: object heights up to 546.1. The largest one of each position is in the table.
- Image: surface 13, sphere with the radius -350.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d8 | d12 |
|---|---|---|---|---|---|---|---|---|
| 1 | 66.686 | 1.25 | -0.1348 | 555.75 | 508 | 66.19 | 23.315 | -0.00048092 |
| 2 | 66.99 | 1.24 | -0.1254 | 595.56 | 546.1 | 65.907 | 22.965 | -0.00057864 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.2818 | 5 | ACRYLIC | asphere |
| 2 | 50.6927 | 17.81595 | air | asphere |
| 3 | infinity | 7.5 | air |  |
| 4 | 54.153 | 19 | BACD5 |  |
| 5 | -184.8429 | 9.65566 | air |  |
| 6 | infinity | 6.2 | air |  |
| 7 | -1368.4931 | 8 | ACRYLIC | asphere |
| 8 | -74.3722 | d8 | air | asphere |
| 9 | -32.2393 | 4 | ACRYLIC | asphere |
| 10 | -38 | 8 | 1.42602 | coupling liquid, 426500 in the patent |
| 11 | infinity | 14.1 | 1.56000 | glass of the tube, 560500 in the patent |
| 12 | -350 | d12 | air |  |
| 13 | -350 |  |  | image |

Index at 546.1 nm: ACRYLIC 1.49378, BACD5 1.59143.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.6519E-06 | -2.2063E-09 | -1.5806E-12 | 2.3455E-15 | -8.3472E-19 | 7.4111E-23 |
| 2 | 0 | -2.8153E-07 | -3.0635E-09 | 3.062E-13 | 1.0863E-15 | -2.78E-19 | 1.3038E-23 |
| 7 | 0 | -3.7496E-06 | 5.0056E-10 | -6.186E-12 | 3.8274E-15 | -2.3407E-18 | 2.4054E-21 |
| 8 | 0 | -5.189E-07 | -3.7034E-09 | 3.8532E-12 | -6.4432E-15 | 5.6659E-18 | -1.2687E-21 |
| 9 | 0 | -1.807E-06 | 1.3298E-08 | -2.7646E-11 | 3.8134E-14 | -2.7761E-17 | 9.0371E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 66.686 | mm | 0.267 | printed | Table 4 |
| magnification_1 | magnification | position 1 | -0.1348 |  | 0.0005392 | printed | Table 4 |
| f_2 | focal length | position 2 | 66.99 | mm | 0.268 | printed | Table 4 |
| magnification_2 | magnification | position 2 | -0.1254 |  | 0.0005016 | printed | Table 4 |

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
