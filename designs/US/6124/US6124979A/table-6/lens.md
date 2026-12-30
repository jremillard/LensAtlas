# Wide projection lens for a liquid crystal television, 21.8 mm, F/1.4, table 6

- lens: US6124979A/table-6
- source: US6124979A
- example: Table 6, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 21.789
- f_number: 1.4
- half_field_deg: 44.35
- wavelength_um: 0.545
- reading: AI

## Description

A wide projection lens with eleven elements for a rear projection television set with liquid crystal
panels, by Hitachi. The last lens, a cooling liquid and the panel touch each other, so no reflection
makes the picture gray. The first, the tenth and the eleventh lens are plastic with aspheric sides.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 545 nm, the wavelength of the patent.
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
| 1 | 147.96 | 4.55 | 1.49345/58 | asphere |
| 2 | 86.767 | 5.2205 | air | asphere |
| 3 | 44.193 | 3 | 1.51877/64.2 |  |
| 4 | 21.182 | 23.562 | air |  |
| 5 | 29.789 | 3 | 1.51877/64.2 |  |
| 6 | 20.1 | 9.6232 | air |  |
| 7 | -48.552 | 3 | 1.51877/64.2 |  |
| 8 | 660.11 | 1.1913 | air |  |
| 9 | 43.164 | 6.2 | 1.85530/23.8 |  |
| 10 | -500 | 1.518 | air |  |
| 11 | 2500 | 5.4 | 1.83945/37.3 |  |
| 12 | -44.783 | 7.9898 | air |  |
| 13 | -27 | 3 | 1.85530/23.8 |  |
| 14 | 30.5 | 17 | 1.69988/55.5 |  |
| 15 | -37.021 | 5.0202 | air |  |
| 16 | 51.145 | 17.5 | 1.62293/60.3 |  |
| 17 | -150 | 6.1451 | air |  |
| 18 | 250 | 8.7 | 1.49345/58 | asphere |
| 19 | -39 | 12.065 | air | asphere |
| 20 | -49 | 3.3 | 1.49345/58 | asphere |
| 21 | 210 | 0 | 1.44712 | cooling liquid |
| 22 | infinity | 12.6 | 1.44712 | cooling liquid |
| 23 | infinity | 1.1 | 1.53994 | panel |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 12.39664 | 9.6932918E-06 | -5.8600449E-09 | 3.5467193E-12 | -1.1651675E-15 |
| 2 | 1.4927969 | 8.5512047E-06 | -4.0863171E-09 | -1.1881694E-12 | 7.6277011E-16 |
| 18 | 61.316223 | -1.4110056E-05 | 9.727426E-09 | 9.5959612E-13 | -2.6249327E-15 |
| 19 | -0.35597545 | 3.6251358E-06 | 9.1730215E-09 | -6.9305013E-12 | 2.5503857E-15 |
| 20 | 0.77164775 | 3.6585247E-05 | -4.5280469E-08 | 4.7434931E-11 | -3.0699276E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.789 | mm | 0.0872 | printed | Table 14 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is printed from the screen to the panel, and a radius is positive in the patent if its
  center lies on the side of the screen. Here a radius is positive if its center lies on the side of
  the panel, so all radii and all aspheric terms have the other sign.
- The cooling liquid touches the last lens: the printed focal length follows only in this way. The
  liquid is entered as a layer of thickness 0 in front of the flat surface 22 of the table.
- Surface 18: the term A6 is taken as -9.727E-9, the text has the exponent -8. Surface 2: the term
  A8 is taken as 1.188E-12, the text has the exponent -13. The neighboring tables have these powers
  of ten, and only with them the light meets on the axis (first term) and off the axis (second
  term).
- Radius 13: 27.00 is taken, as in other tables of the patent. The text has 27.05, with which the
  seventh and eighth lens together differ from the printed power by 0.45 %.
- Edge of the field: at the full angle the lower rays pass the first surface farther out than its
  formula reaches (40 mm), so the outermost bundle is cut. Up to 43 degrees the light meets within
  0.01 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
