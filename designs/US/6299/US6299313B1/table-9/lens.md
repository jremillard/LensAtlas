# Wide projection lens for a liquid crystal television, 21.9 mm, F/1.39, table 9

- lens: US6299313B1/table-9
- source: US6299313B1
- example: Table 9, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 1.39
- half_field_deg: 44.35
- wavelength_um: 0.545
- reading: AI

## Description

Eleven lenses throw the picture of a liquid crystal panel (1.6 inch) onto a 50 inch screen from only
65 cm away. Plastic lenses with aspheric surfaces correct the picture. A liquid that touches the
last lens cools the panel.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 545 nm, the Abbe number at the d line. The patent gives no Abbe number for
  the liquid and the panel.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 650 from surface 1.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 147.96 | 4.55 | 1.49345 / 58 | asphere |
| 2 | 74.561 | 13.427 | air | asphere |
| 3 | 61.252 | 3 | 1.51877 / 64.2 |  |
| 4 | 25.86 | 9 | air |  |
| 5 | 37.893 | 3 | 1.51877 / 64.2 |  |
| 6 | 20.5 | 14.604 | air |  |
| 7 | -82 | 2.7 | 1.51877 / 64.2 |  |
| 8 | 500 | 0.99065 | air |  |
| 9 | 42.858 | 5.7 | 1.85530 / 23.8 |  |
| 10 | -1000 | 0.18021 | air |  |
| 11 | 2334.3 | 4.9 | 1.83945 / 37.3 |  |
| 12 | -49 | 9.2642 | air |  |
| 13 | -27.05 | 3 | 1.85530 / 23.8 |  |
| 14 | 30.5 | 18 | 1.69988 / 55.5 |  |
| 15 | -39.265 | 6.1262 | air |  |
| 16 | 47.939 | 17.5 | 1.62293 / 60.3 |  |
| 17 | -100 | 8.5928 | air |  |
| 18 | 250 | 8.7 | 1.49345 / 58 | asphere |
| 19 | -39 | 9.7711 | air | asphere |
| 20 | -47.5 | 3.3 | 1.49345 / 58 | asphere |
| 21 | 210 | 0 | 1.44712 | cooling liquid |
| 22 | infinity | 3.24 | 1.44712 | cooling liquid |
| 23 | infinity | 0.9 | 1.51873 | polarizer |
| 24 | infinity | 5.5 | 1.44712 | cooling liquid |
| 25 | infinity | 4.1 | 1.46624 | panel |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 14.993329 | 9.1332795E-06 | -6.1285022E-09 | 2.9681535E-12 | -2.8040136E-16 |
| 2 | 4.6389408 | 8.7577673E-06 | -6.8826687E-09 | 2.4833651E-12 | 1.519012E-16 |
| 18 | 96.816071 | -2.032773E-05 | 9.6633279E-09 | 9.5667094E-13 | -9.1837379E-15 |
| 19 | 0.66361237 | 4.8277897E-06 | 1.7351425E-08 | -1.7273377E-11 | 1.2118724E-14 |
| 20 | 1.3448458 | 4.5566587E-05 | -5.5138852E-08 | 3.4320102E-11 | -8.8926296E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.874 | mm | 0.0875 | printed | Table 14 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 18: the term A6 is taken as 9.6633E-09, the text has the exponent -8. Surface 19: the term
  A6 is taken as 1.7351E-08, the text has the exponent -9. The neighboring tables have these powers
  of ten. As printed the light on the axis is spread over 0.95 mm (rms), with them over 0.1 mm, and
  the light of the field meets too.
- The table is printed from the screen to the panel, and a radius is positive in the patent if its
  center lies on the side of the screen. All radii and all aspheric terms have the other sign here.
- The cooling liquid touches the last lens: the printed focal length follows only in this way. The
  liquid is entered as a layer of thickness 0 in front of the flat surface 22 of the table.
- The sum of the table agrees with the printed length of the lens (160.05 mm).
- Edge of the field: at the full angle the rays pass the first surface farther out than its formula
  reaches.
- The other lenses of this patent are the same as those of US6124979A.
- The table was read by an AI from the text of the patent and traced before it was taken.
