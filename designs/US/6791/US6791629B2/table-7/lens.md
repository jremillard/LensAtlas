# US6791629B2: projection television lens, 76.649 mm, F/1.24, table 7

- lens: US6791629B2/table-7
- source: US6791629B2
- example: Table 7, in text.md
- type: projection lens, television tube
- elements: 5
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
- Stop: 25.47 behind surface 4, as printed in the patent.
- Aperture: see the table.
- Field: object heights up to 660.4. The largest one of each position is in the table.
- Image: surface 14, sphere with the radius -350.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d9 | d13 |
|---|---|---|---|---|---|---|---|---|
| 1 | 76.649 | 1.24 | -0.1123 | 764.01 | 609.6 | 70.957 | 22.008 | -0.00043139 |
| 2 | 76.989 | 1.23 | -0.1037 | 824.34 | 660.4 | 70.989 | 21.625 | -0.00045355 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.5799 | 5 | ACRYLIC | asphere |
| 2 | 58.6349 | 23.95383 | air | asphere |
| 3 | infinity | -5 | air |  |
| 4 | 62.5 | 30 | BACD5 |  |
| 5 | -62.5 | 6 | FD1 |  |
| 6 | -109.4412 | 7.91182 | air |  |
| 7 | infinity | 9 | air |  |
| 8 | 1249.709 | 7.3 | ACRYLIC | asphere |
| 9 | -155.2043 | d9 | air | asphere |
| 10 | -36.3132 | 4 | ACRYLIC | asphere |
| 11 | -40 | 9 | 1.43740 | coupling liquid, 437500 in the patent |
| 12 | infinity | 14.1 | 1.56301 | glass of the tube, 563500 in the patent |
| 13 | -350 | d13 | air |  |
| 14 | -350 |  |  | image |

Index at 546.1 nm: ACRYLIC 1.49378, BACD5 1.59140, FD1 1.72310.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -8.144E-07 | -1.751E-09 | -1.8974E-12 | 2.2461E-15 | -7.9927E-19 | 9.4647E-23 |
| 2 | 0 | 3.8379E-07 | -3.1875E-09 | 2.7201E-13 | 9.8151E-16 | -3.8636E-19 | 4.0804E-23 |
| 8 | 0 | -2.3042E-06 | 1.3927E-09 | -6.3058E-12 | 4.6078E-15 | -2.3532E-18 | -1.3804E-21 |
| 9 | 0 | -2.0737E-07 | -3.7147E-09 | 3.3365E-12 | -4.813E-15 | 2.4878E-18 | -1.6154E-21 |
| 10 | 0 | -2.9061E-06 | 1.299E-08 | -3.2841E-11 | 4.4971E-14 | -3.1733E-17 | 8.8946E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76.649 | mm | 0.307 | printed | Table 7 |
| magnification_1 | magnification | position 1 | -0.1123 |  | 0.0004492 | printed | Table 7 |
| f_2 | focal length | position 2 | 76.989 | mm | 0.308 | printed | Table 7 |
| magnification_2 | magnification | position 2 | -0.1037 |  | 0.0004148 | printed | Table 7 |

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
