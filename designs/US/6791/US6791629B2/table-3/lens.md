# US6791629B2: projection television lens, 71.446 mm, F/1.25, table 3

- lens: US6791629B2/table-3
- source: US6791629B2
- example: Table 3, in text.md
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
- Stop: 17.2 behind surface 4, as printed in the patent.
- Aperture: see the table.
- Field: object heights up to 546.1. The largest one of each position is in the table.
- Image: surface 13, sphere with the radius -350.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d8 | d12 |
|---|---|---|---|---|---|---|---|---|
| 1 | 71.446 | 1.25 | -0.1317 | 609.1 | 520 | 70.943 | 25.247 | 0.001456 |
| 2 | 71.675 | 1.24 | -0.1254 | 638.48 | 546.1 | 70.949 | 24.977 | 0.0025459 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.3339 | 5 | ACRYLIC | asphere |
| 2 | 53.0103 | 24.84693 | air | asphere |
| 3 | infinity | 2 | air |  |
| 4 | 59.6426 | 19 | BACD5 |  |
| 5 | -192.5244 | 11.61157 | air |  |
| 6 | infinity | 8 | air |  |
| 7 | 481.8461 | 7 | ACRYLIC | asphere |
| 8 | -104.5012 | d8 | air | asphere |
| 9 | -34.6426 | 4 | ACRYLIC | asphere |
| 10 | -40 | 8 | 1.42600 | coupling liquid, 426500 in the patent |
| 11 | infinity | 14.1 | 1.56000 | glass of the tube, 560500 in the patent |
| 12 | -350 | d12 | air |  |
| 13 | -350 |  |  | image |

Index at 546.1 nm: ACRYLIC 1.49378, BACD5 1.59141.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.1919E-06 | -2.0822E-09 | -1.6166E-12 | 2.3016E-15 | -8.4967E-19 | 9.2699E-23 |
| 2 | 0 | 1.2041E-08 | -3.0791E-09 | 2.2114E-13 | 1.0685E-15 | -2.9072E-19 | -1.0694E-23 |
| 7 | 0 | -1.2221E-06 | 6.425E-10 | -4.6001E-12 | 5.7333E-15 | -3.6797E-18 | -1.6723E-22 |
| 8 | 0 | 1.1519E-06 | -3.1235E-09 | 5.3427E-12 | -6.8128E-15 | 5.1321E-18 | -2.5124E-21 |
| 9 | 0 | -1.2127E-06 | 1.4555E-08 | -3.38E-11 | 4.3653E-14 | -2.7959E-17 | 7.4638E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.446 | mm | 0.286 | printed | Table 3 |
| magnification_1 | magnification | position 1 | -0.1317 |  | 0.0005268 | printed | Table 3 |
| f_2 | focal length | position 2 | 71.675 | mm | 0.287 | printed | Table 3 |
| magnification_2 | magnification | position 2 | -0.1254 |  | 0.0005016 | printed | Table 3 |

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
