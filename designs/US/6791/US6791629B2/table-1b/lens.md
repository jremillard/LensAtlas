# US6791629B2: projection television lens for the blue tube, 76.755 mm, F/1.24, table 1B

- lens: US6791629B2/table-1b
- source: US6791629B2
- example: Table 1B, in text.md
- type: projection lens, television tube
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- object_field_mm: 1320.8
- wavelength_um: 0.48
- reading: AI

## Description

Throws the picture of a television tube onto a screen from behind, for the blue tube. One glass lens
has nearly all the power; plastic lenses with aspheric surfaces correct the picture. The last lens
is coupled to the glass of the tube by a liquid. By U.S. Precision Lens (later 3M). The lens is set
for 2 screen sizes.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are given by name or as an index. The index is that at the blue line F' (480.0 nm), see
  below the table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 6.
- Aperture: see the table.
- Field: object heights up to 660.4. The largest one of each position is in the table.
- Image: surface 14, sphere with the radius -350.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d9 | d13 |
|---|---|---|---|---|---|---|---|---|
| 1 | 76.755 | 1.24 | -0.1123 | 760.42 | 609.6 | 75.769 | 26.614 | 0.00012332 |
| 2 | 77.074 | 1.23 | -0.1037 | 820.61 | 660.4 | 75.818 | 26.255 | 0.00037637 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.508 | 5 | ACRYLIC | asphere |
| 2 | 55.0776 | 16.91225 | air | asphere |
| 3 | infinity | 7.5 | air |  |
| 4 | 66.567 | 21 | BACD5 |  |
| 5 | -172.3992 | -4.61 | air |  |
| 6 | infinity | 15.67055 | air | stop, not a row of the patent |
| 7 | infinity | 8.67071 | air |  |
| 8 | -581.3852 | 7.3 | ACRYLIC | asphere |
| 9 | -84.6132 | d9 | air | asphere |
| 10 | -37.11 | 4 | ACRYLIC | asphere |
| 11 | -44 | 9 | 1.44189 | coupling liquid, 442101 in the patent |
| 12 | infinity | 14.1 | 1.56878 | glass of the tube, 569101 in the patent |
| 13 | -350 | d13 | air |  |
| 14 | -350 |  |  | image |

Index at 480 nm: ACRYLIC 1.49827, BACD5 1.59634.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.606E-06 | -2.4391E-09 | -1.4654E-12 | 2.3224E-15 | -8.4118E-19 | 8.7791E-23 |
| 2 | 0 | -7.4115E-07 | -3.1537E-09 | 1.2078E-13 | 1.1316E-15 | -2.6881E-19 | -2.6357E-23 |
| 8 | 0 | -2.3299E-06 | 2.4195E-09 | -5.81E-12 | 4.449E-15 | 1.6512E-19 | -1.0406E-21 |
| 9 | 0 | -3.7383E-07 | -3.6568E-10 | 1.5762E-12 | -4.6043E-15 | 5.9384E-18 | -2.498E-21 |
| 10 | 0 | -4.4366E-07 | 1.0848E-08 | -2.7056E-11 | 3.655E-14 | -2.4099E-17 | 6.3324E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76.755 | mm | 0.307 | printed | Table 1B |
| magnification_1 | magnification | position 1 | -0.1123 |  | 0.0004492 | printed | Table 1B |
| f_2 | focal length | position 2 | 77.074 | mm | 0.308 | printed | Table 1B |
| magnification_2 | magnification | position 2 | -0.1037 |  | 0.0004148 | printed | Table 1B |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. Its distance and height, the size of the stop and the distance of the
  picture are all printed in the patent. The heights are half the diagonal of the screen.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The patent prints the shift between the two, and it follows from the table
  within 0.012 mm.
- Misprint: the magnification of position 1 is printed without its minus sign.
- The patent does not say that the picture is curved. It lies on the inner face of the tube, the
  last surface, so the radius of that surface is taken. With it the picture is sharp over the whole
  field (0.01 to 0.1 mm).
- The patent puts the stop 4.61 mm in front of surface 5, seen in the air behind this surface,
  although glass is there. This is how the printed distance of the entrance pupil (40.686 mm) comes
  out. So an extra row with a negative thickness is needed; from surface 7 on the numbers are one
  higher than in the patent.
- The patent prints only names or six digits for the materials. The index of each follows from the
  printed powers of the single lenses. The wavelength is told with the drawings: FIG. 1D shows this
  table with blue light of 480 nm. The index of the named glass is that at the blue line F' (480.0
  nm).
- The table was read by an AI from the text of the patent and traced before it was taken.
