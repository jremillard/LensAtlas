# Wide projection lens for a liquid crystal television, 22.0 mm, F/1.36, table 3

- lens: US6124979A/table-3
- source: US6124979A
- example: Table 3, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 21.987
- f_number: 1.36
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
| 2 | 97.03 | 13.427 | air | asphere |
| 3 | 70.1 | 3 | 1.51877/64.2 |  |
| 4 | 25.7 | 9 | air |  |
| 5 | 35.429 | 3 | 1.51877/64.2 |  |
| 6 | 20.5 | 14.604 | air |  |
| 7 | -73.269 | 2.7 | 1.51877/64.2 |  |
| 8 | 500 | 2.0355 | air |  |
| 9 | 43.019 | 5.7 | 1.85530/23.8 |  |
| 10 | -750 | 1.3161 | air |  |
| 11 | 2500 | 4.9 | 1.83945/37.3 |  |
| 12 | -53.05 | 9.7245 | air |  |
| 13 | -27 | 3 | 1.85530/23.8 |  |
| 14 | 30.5 | 18 | 1.69988/55.5 |  |
| 15 | -38.186 | 3.4115 | air |  |
| 16 | 48.256 | 17.5 | 1.62293/60.3 |  |
| 17 | -100 | 8.9737 | air |  |
| 18 | 250 | 8.7 | 1.49345/58 | asphere |
| 19 | -39 | 9.5925 | air | asphere |
| 20 | -49 | 3.3 | 1.49345/58 | asphere |
| 21 | 210 | 0 | 1.44712 | cooling liquid |
| 22 | infinity | 3.24 | 1.44712 | cooling liquid |
| 23 | infinity | 0.9 | 1.51877 | polarizer plate |
| 24 | infinity | 5.5 | 1.44712 | cooling liquid |
| 25 | infinity | 4.1 | 1.46624 | panel |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 10.716287 | 8.6019281E-06 | -5.02455E-09 | 2.4379249E-12 | -9.5389081E-16 |
| 2 | 1.632086 | 8.8180996E-06 | -4.6148401E-09 | -3.2887316E-13 | 3.7371178E-16 |
| 18 | -199.15547 | -1.661542E-05 | 1.453855E-08 | 5.930611E-12 | -1.2316672E-14 |
| 19 | 0.470848 | 9.8785667E-06 | 1.3767643E-08 | -5.7808515E-12 | 1.316531E-15 |
| 20 | 1.3577642 | 5.1724826E-05 | -7.6189598E-08 | 7.6165477E-11 | -3.9655867E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.987 | mm | 0.0879 | printed | Table 14 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is printed from the screen to the panel, and a radius is positive in the patent if its
  center lies on the side of the screen. Here a radius is positive if its center lies on the side of
  the panel, so all radii and all aspheric terms have the other sign.
- The cooling liquid touches the last lens: the printed focal length follows only in this way. The
  liquid is entered as a layer of thickness 0 in front of the flat surface 22 of the table.
- Radius 13: 27.00 is taken, as in other tables of the patent. The text has 27.05, with which the
  seventh and eighth lens together have -94.93 instead of the printed -94.52. With 27.00 the focal
  length is 21.986 (printed 21.987).
- The table was read by an AI from the text of the patent and traced before it was taken.
