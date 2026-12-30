# US6791629B2: projection television lens, 76.832 mm, F/1.24, table 6

- lens: US6791629B2/table-6
- source: US6791629B2
- example: Table 6, in text.md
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
- Stop: surface 7.
- Aperture: see the table.
- Field: object heights up to 660.4. The largest one of each position is in the table.
- Image: surface 15, sphere with the radius -350.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d10 | d14 |
|---|---|---|---|---|---|---|---|---|
| 1 | 76.832 | 1.24 | -0.1123 | 764.72 | 609.6 | 73.419 | 25.453 | -0.00016624 |
| 2 | 77.17 | 1.23 | -0.1037 | 825.16 | 660.4 | 73.48 | 25.069 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.8103 | 5 | ACRYLIC | asphere |
| 2 | 52.5368 | 10.16775 | air | asphere |
| 3 | infinity | 7.5 | air |  |
| 4 | 67.73 | 27 | BACD5 |  |
| 5 | -67.73 | 5 | F2 |  |
| 6 | -119.2142 | -6.13 | air |  |
| 7 | infinity | 14.43147 | air | stop, not a row of the patent |
| 8 | infinity | 8.67071 | air |  |
| 9 | -318.9673 | 7.3 | ACRYLIC | asphere |
| 10 | -83.1955 | d10 | air | asphere |
| 11 | -36.9497 | 4 | ACRYLIC | asphere |
| 12 | -43 | 9 | 1.43740 | coupling liquid, 437500 in the patent |
| 13 | infinity | 14.1 | 1.56301 | glass of the tube, 563500 in the patent |
| 14 | -350 | d14 | air |  |
| 15 | -350 |  |  | image |

Index at 546.1 nm: ACRYLIC 1.49378, BACD5 1.59140, F2 1.62408.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.6427E-06 | -2.432E-09 | -1.5053E-12 | 2.3008E-15 | -8.4731E-19 | 9.1176E-23 |
| 2 | 0 | -7.1469E-07 | -3.1506E-09 | 7.9027E-14 | 1.1139E-15 | -2.6303E-19 | -2.8511E-23 |
| 9 | 0 | -2.3508E-06 | 1.4105E-09 | -6.3228E-12 | 4.153E-15 | -2.07E-19 | -1.431E-21 |
| 10 | 0 | -7.8771E-07 | -1.4709E-09 | 1.1503E-12 | -4.893E-15 | 5.6562E-18 | -2.6873E-21 |
| 11 | 0 | -2.1861E-06 | 1.1653E-08 | -2.6999E-11 | 3.6009E-14 | -2.4483E-17 | 6.8304E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76.832 | mm | 0.307 | printed | Table 6 |
| magnification_1 | magnification | position 1 | -0.1123 |  | 0.0004492 | printed | Table 6 |
| f_2 | focal length | position 2 | 77.17 | mm | 0.309 | printed | Table 6 |
| magnification_2 | magnification | position 2 | -0.1037 |  | 0.0004148 | printed | Table 6 |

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
- The patent puts the stop 6.13 mm in front of surface 6, seen in the air behind this surface,
  although glass is there. This is how the printed distance of the entrance pupil (40.319 mm) comes
  out. So an extra row with a negative thickness is needed; from surface 8 on the numbers are one
  higher than in the patent.
- The patent prints only names or six digits for the materials. The index of each follows from the
  printed powers of the single lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
