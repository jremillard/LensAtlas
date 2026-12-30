# US6509937B1: projection television lens, 76.723 mm, F/1.18, table 4

- lens: US6509937B1/table-4
- source: US6509937B1
- example: Table 4, in text.md
- type: projection lens, television tube
- elements: 5
- surfaces: sphere, even asphere, conic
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
- Stop: surface 5.
- Aperture: see the table.
- Field: object heights up to 762. The largest one of each position is in the table.
- Image: surface 15, sphere with the radius -350.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d10 | d14 |
|---|---|---|---|---|---|---|---|---|
| 1 | 76.723 | 1.18 | -0.1078 | 790.87 | 635 | 80.312 | 25.191 | -0.00021628 |
| 2 | 77.375 | 1.15 | -0.0898 | 941.19 | 762 | 81.759 | 24.361 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.3377 | 9 | ACRYLIC | asphere |
| 2 | 91.114 | 10.41842 | air | asphere |
| 3 | -406.6947 | 9 | ACRYLIC | asphere |
| 4 | -618.5699 | 9.53 | air | asphere |
| 5 | infinity | -8.97812 | air | stop, not a row of the patent |
| 6 | 69.7589 | 23 | SK18 |  |
| 7 | -188.9344 | 9.58138 | air |  |
| 8 | infinity | 5.79474 | air |  |
| 9 | -3588.2802 | 12 | ACRYLIC | asphere |
| 10 | -111.8675 | d10 | air | asphere |
| 11 | -40.042 | 4 | ACRYLIC | asphere |
| 12 | -45 | 9 | 1.43200 | coupling liquid, 432500 in the patent |
| 13 | infinity | 14.1 | 1.56199 | glass of the tube, 562500 in the patent |
| 14 | -350 | d14 | air |  |
| 15 | -350 |  |  | image |

Index at 546.1 nm: ACRYLIC 1.49378, SK18 1.64129.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.1988E-06 | -5.846E-10 | -4.2792E-13 | 8.3067E-17 | 1.4019E-19 | -4.0002E-23 |
| 2 | 2.535 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0 | 2.0254E-06 | 5.0741E-10 | -1.9433E-13 | 2.6647E-17 | 5.0827E-20 | -6.2367E-23 |
| 4 | 0 | 1.2451E-06 | -4.8854E-10 | -1.5756E-13 | 1.0043E-16 | 1.0073E-19 | -7.879E-23 |
| 9 | 0 | 4.8154E-08 | -1.5852E-09 | 4.3827E-12 | -4.4697E-15 | 2.092E-18 | -4.0078E-22 |
| 10 | 0 | 2.0855E-07 | 3.9434E-09 | -7.0469E-12 | 8.8524E-15 | -5.322E-18 | 1.35E-21 |
| 11 | 0 | -4.5889E-06 | 1.6253E-08 | -3.1557E-11 | 3.6166E-14 | -2.2102E-17 | 5.6074E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76.723 | mm | 0.307 | printed | Table 4 |
| magnification_1 | magnification | position 1 | -0.1078 |  | 0.0004312 | printed | Table 4 |
| f_2 | focal length | position 2 | 77.375 | mm | 0.309 | printed | Table 4 |
| magnification_2 | magnification | position 2 | -0.0898 |  | 0.0003592 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. Its distance and height, the size of the stop and the distance of the
  picture are all printed in the patent. The heights are half the diagonal of the screen.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The patent prints the shift between the two, and it follows from the table
  within 0.012 mm.
- The patent puts the stop 9.53 mm behind surface 4, seen in the air behind this surface, although
  the next lens is there. This is how the printed distance of the entrance pupil (35.572 mm) comes
  out. So an extra row with a negative thickness behind it is needed; from surface 6 on the numbers
  are one higher than in the patent.
- The patent prints only names or six digits for the materials. The index of each follows from the
  printed powers of the single lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
