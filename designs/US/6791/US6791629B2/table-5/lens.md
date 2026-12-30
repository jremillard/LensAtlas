# US6791629B2: projection television lens, 82.274 mm, F/1.39, table 5

- lens: US6791629B2/table-5
- source: US6791629B2
- example: Table 5, in text.md
- type: projection lens, television tube
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- object_field_mm: 1397.0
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
- Stop: 0.78 behind surface 5, as printed in the patent.
- Aperture: see the table.
- Field: object heights up to 698.5. The largest one of each position is in the table.
- Image: surface 13, sphere with the radius -350.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d8 | d12 |
|---|---|---|---|---|---|---|---|---|
| 1 | 82.274 | 1.39 | -0.1056 | 860.41 | 698.5 | 67.551 | 31.252 | 0 |
| 2 | 81.389 | 1.4 | -0.1263 | 725.13 | 584.2 | 68.348 | 32.345 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.8175 | 5 | ACRYLIC | asphere |
| 2 | 51.3029 | 23.0439 | air | asphere |
| 3 | infinity | 4 | air |  |
| 4 | 73.8 | 18 | BACD5 |  |
| 5 | -149.6273 | 12 | air |  |
| 6 | infinity | 13.27802 | air |  |
| 7 | -595.364 | 6.5 | ACRYLIC | asphere |
| 8 | -98.1725 | d8 | air | asphere |
| 9 | -41.0654 | 4 | ACRYLIC | asphere |
| 10 | -50 | 9 | 1.43500 | coupling liquid, 435500 in the patent |
| 11 | infinity | 14.1 | 1.56199 | glass of the tube, 562500 in the patent |
| 12 | -350 | d12 | air |  |
| 13 | -350 |  |  | image |

Index at 546.1 nm: ACRYLIC 1.49377, BACD5 1.59141.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.5164E-06 | -3.1781E-09 | 6.8174E-13 | 9.0785E-16 | -4.9563E-19 | 6.5479E-23 |
| 2 | 0 | -2.0075E-06 | -3.2893E-09 | 1.1892E-12 | 6.6158E-16 | -3.887E-19 | 3.708E-23 |
| 7 | 0 | -9.7221E-07 | -6.3343E-10 | 1.9162E-12 | -2.8194E-15 | 1.9415E-18 | -5.9326E-22 |
| 8 | 0 | 1.2956E-07 | 9.0572E-10 | -2.6712E-12 | 4.3006E-15 | -2.8414E-18 | 6.1162E-22 |
| 9 | 0 | -1.8419E-06 | 1.3281E-08 | -2.42E-11 | 2.421E-14 | -1.225E-17 | 2.5283E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.274 | mm | 0.329 | printed | Table 5 |
| magnification_1 | magnification | position 1 | -0.1056 |  | 0.0004224 | printed | Table 5 |
| f_2 | focal length | position 2 | 81.389 | mm | 0.326 | printed | Table 5 |
| magnification_2 | magnification | position 2 | -0.1263 |  | 0.0005052 | printed | Table 5 |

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
