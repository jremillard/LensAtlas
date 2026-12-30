# Wide projection lens for a liquid crystal television, 21.8 mm, F/1.37, table 5

- lens: US6124979A/table-5
- source: US6124979A
- example: Table 5, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 21.847
- f_number: 1.37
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
| 2 | 86.767 | 8.4469 | air | asphere |
| 3 | 44.842 | 3 | 1.51877/64.2 |  |
| 4 | 21.182 | 21 | air |  |
| 5 | 30.878 | 3 | 1.51877/64.2 |  |
| 6 | 20.7 | 9.7495 | air |  |
| 7 | -53.871 | 2.7 | 1.51877/64.2 |  |
| 8 | 500 | 1.1884 | air |  |
| 9 | 43.164 | 5.7 | 1.85530/23.8 |  |
| 10 | -750 | 1.0794 | air |  |
| 11 | 2500 | 4.9 | 1.83945/37.3 |  |
| 12 | -46.069 | 8.9167 | air |  |
| 13 | -27 | 3 | 1.85530/23.8 |  |
| 14 | 30.5 | 18 | 1.69988/55.5 |  |
| 15 | -39.041 | 1.5745 | air |  |
| 16 | 54.386 | 17.5 | 1.62293/60.3 |  |
| 17 | -100 | 6.7988 | air |  |
| 18 | 250 | 8.7 | 1.49345/58 | asphere |
| 19 | -39 | 12.534 | air | asphere |
| 20 | -49 | 3.3 | 1.49345/58 | asphere |
| 21 | 210 | 0 | 1.44712 | cooling liquid |
| 22 | infinity | 12.85 | 1.44712 | cooling liquid |
| 23 | infinity | 0.8 | 1.46624 | panel |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 11.441268 | 9.0499234E-06 | -5.6201905E-09 | 3.1693155E-12 | -1.2049016E-15 |
| 2 | 1.2263718 | 8.3923887E-06 | -4.0407251E-09 | -1.1534393E-12 | 6.1877154E-16 |
| 18 | 62.173401 | -1.4569459E-05 | 9.4866586E-09 | 1.2774174E-12 | -3.626724E-15 |
| 19 | -0.54561371 | 3.2846974E-06 | 7.9516838E-09 | -4.9922046E-12 | 5.0510184E-16 |
| 20 | -3.1018276 | 3.4424069E-05 | -5.1272441E-08 | 5.1093518E-11 | -3.1473061E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.847 | mm | 0.0874 | printed | Table 14 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is printed from the screen to the panel, and a radius is positive in the patent if its
  center lies on the side of the screen. Here a radius is positive if its center lies on the side of
  the panel, so all radii and all aspheric terms have the other sign.
- The cooling liquid touches the last lens: the printed focal length follows only in this way. The
  liquid is entered as a layer of thickness 0 in front of the flat surface 22 of the table.
- Radius 6: -20.7 is taken, the text has -22.700. With 22.7 the third lens has a focal length of
  -188.9 instead of the printed -134.6 (Table 15), and the whole lens has 22.35 instead of 21.847.
  With 20.7 both fit.
- The table was read by an AI from the text of the patent and traced before it was taken.
