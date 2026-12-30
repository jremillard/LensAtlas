# Projection lens for liquid crystal panels, table 3

- lens: US5745297A/table-3
- source: US5745297A
- example: Table 3 in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 50.269
- magnification: -0.0517
- wavelength_um: 0.5461
- reading: AI

## Description

A projection lens by Mitsubishi with a very long space behind the front group, so that a mirror fits
between. The table runs from the screen to the liquid crystal panel. The light leaves the panel
nearly parallel to the axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 896.6048 from surface 1.
- Stop: surface 7.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.22601 | 9.34308 | 1.4916 / 52.18 | element 1, asphere |
| 2 | 44.50944 | 28.373802 | air | asphere |
| 3 | 53.54845 | 8.546441 | 1.624078 / 36.37 | element 2 |
| 4 | 28.59266 | 70.905719 | air |  |
| 5 | -162.85411 | 4.072817 | 1.704438 / 30.05 | element 3 |
| 6 | -52.8745 | 4.5 | air |  |
| 7 | infinity | 68.41147 | air | stop |
| 8 | -64.69179 | 4 | 1.85503 / 23.83 | element 4 |
| 9 | 210.79145 | 10.157529 | 1.699796 / 55.46 | element 5 |
| 10 | -111.54865 | 0.1 | air |  |
| 11 | 130.02599 | 16.392726 | 1.625548 / 58.12 | element 6 |
| 12 | -147.48293 | 8.968965 | air |  |
| 13 | -804.31942 | 10.817984 | 1.4916 / 52.18 | element 7, asphere |
| 14 | -72.52239 | 24.081147 | air | asphere |
| 15 | infinity | 71 | 1.518718 / 64.2 | prism of the color combiner |
| 16 | infinity | 16.746643 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -2.810685 | 2.05135E-07 | -7.79654E-11 | 2.77495E-14 | -6.57845E-18 |
| 2 | -0.991893 | -4.02165E-06 | -5.60368E-11 | -7.13993E-14 | 3.9292E-18 |
| 13 | 31.502864 | -4.80426E-09 | -6.27383E-10 | 1.90062E-13 | -2.46875E-17 |
| 14 | -0.288962 | 5.29709E-07 | -6.06817E-10 | 1.9773E-13 | -2.53348E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| d1_over_f | space between groups 1 and 2 divided by the focal length |  | 1.41052 |  | 0.00564208 | printed | Table 3, text.md |
| f2_over_f3 | focal length of group 2 divided by that of group 3 | surfaces 5 to 6 and 8 to 14 | 1.07435 |  | 0.0042974 | printed | Table 3, text.md |
| f1_over_f | focal length of group 1 divided by that of the lens | surfaces 1 to 4, size only | -1.43328 |  | 0.00573312 | printed | Table 3, text.md; printed without sign |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The magnification is calculated from the table: the screen is 19.3 times larger than the panel.
- The table prints -54.69179 for the radius of surface 8. With -64.69179 the three printed ratios
  (1.41052, 1.07435 and 1.43328) follow; with the printed number they come out as 1.223, 0.905 and
  1.243.
- The table was read by an AI from the text of the patent and traced before it was taken.
