# US6791629B2: projection television lens for the red tube, 77.494 mm, F/1.23, table 8R

- lens: US6791629B2/table-8r
- source: US6791629B2
- example: Table 8R, in text.md
- type: projection lens, television tube
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- object_field_mm: 1574.8
- wavelength_um: 0.6438
- reading: AI

## Description

Throws the picture of a television tube onto a screen from behind, for the red tube. One glass lens
has nearly all the power; plastic lenses with aspheric surfaces correct the picture. The last lens
is coupled to the glass of the tube by a liquid. By U.S. Precision Lens (later 3M). The lens is set
for 2 screen sizes.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are given by name or as an index. The index is that at the red line C' (643.8 nm), see
  below the table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 22.87 behind surface 4, as printed in the patent.
- Aperture: see the table.
- Field: object heights up to 787.4. The largest one of each position is in the table.
- Image: surface 14, sphere with the radius -350.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d9 | d13 |
|---|---|---|---|---|---|---|---|---|
| 1 | 77.494 | 1.23 | -0.0963 | 884.01 | 711.2 | 72.122 | 20.45 | -0.010365 |
| 2 | 77.91 | 1.22 | -0.0869 | 976.13 | 787.4 | 72.258 | 20 | -0.0045926 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.1461 | 5 | ACRYLIC | asphere |
| 2 | 53.8801 | 23.1977 | air | asphere |
| 3 | infinity | -2 | air |  |
| 4 | 64 | 30 | BACD18 |  |
| 5 | -64 | 7 | FD14 |  |
| 6 | -116.2797 | 5.22161 | air |  |
| 7 | infinity | 12 | air |  |
| 8 | -264.3354 | 7.3 | ACRYLIC | asphere |
| 9 | -92.7348 | d9 | air | asphere |
| 10 | -35.65 | 4 | ACRYLIC | asphere |
| 11 | -40 | 9 | 1.43316 | coupling liquid, 437500 in the patent |
| 12 | infinity | 14.1 | 1.55755 | glass of the tube, 563500 in the patent |
| 13 | -350 | d13 | air |  |
| 14 | -350 |  |  | image |

Index at 643.8 nm: ACRYLIC 1.48960, BACD18 1.63562, FD14 1.75486.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.5805E-06 | -1.5334E-09 | -1.8486E-12 | 2.2341E-15 | -8.0476E-19 | 9.1471E-23 |
| 2 | 0 | -6.0069E-07 | -2.7534E-09 | 1.1799E-13 | 9.9301E-16 | -3.2345E-19 | 1.0905E-23 |
| 8 | 0 | -3.9273E-06 | 1.7096E-09 | -5.6384E-12 | 3.6138E-15 | -2.0924E-18 | 5.6175E-22 |
| 9 | 0 | -1.8177E-06 | -1.9054E-09 | 2.0396E-12 | -4.0608E-15 | 3.0507E-18 | -1.0959E-21 |
| 10 | 0 | -1.6986E-06 | 1.4046E-08 | -3.5551E-11 | 4.7576E-14 | -3.1232E-17 | 8.245E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 77.494 | mm | 0.31 | printed | Table 8R |
| magnification_1 | magnification | position 1 | -0.0963 |  | 0.0003852 | printed | Table 8R |
| f_2 | focal length | position 2 | 77.91 | mm | 0.312 | printed | Table 8R |
| magnification_2 | magnification | position 2 | -0.0869 |  | 0.0003476 | printed | Table 8R |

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
  printed powers of the single lenses. The wavelength is told with the drawings: FIG. 8F shows this
  table with red light of 644 nm. The index of the named glass is that at the red line C' (643.8
  nm). The six digits are those of the green table and do not fit this color.
- The table was read by an AI from the text of the patent and traced before it was taken.
