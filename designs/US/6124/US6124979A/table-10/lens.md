# Wide projection lens for a liquid crystal television, 21.9 mm, F/1.41, table 10

- lens: US6124979A/table-10
- source: US6124979A
- example: Table 10, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 21.854
- f_number: 1.41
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
| 2 | 77.045 | 13.427 | air | asphere |
| 3 | 67.366 | 3 | 1.51877/64.2 |  |
| 4 | 25.86 | 9 | air |  |
| 5 | 38.558 | 3 | 1.51877/64.2 |  |
| 6 | 20.5 | 14.604 | air |  |
| 7 | -82 | 2.7 | 1.51877/64.2 |  |
| 8 | 500 | 0.80331 | air |  |
| 9 | 42.628 | 5.7 | 1.85530/23.8 |  |
| 10 | -1000 | 0.8744 | air |  |
| 11 | 2334.3 | 4.9 | 1.83945/37.3 |  |
| 12 | -49 | 9.0752 | air |  |
| 13 | -27.05 | 3 | 1.85530/23.8 |  |
| 14 | 30.5 | 18 | 1.69988/55.5 |  |
| 15 | -38.38 | 5.7685 | air |  |
| 16 | 48.639 | 17.5 | 1.62293/60.3 |  |
| 17 | -103.32 | 9.8488 | air |  |
| 18 | 502.17 | 8.7 | 1.49345/58 | asphere |
| 19 | -39 | 9.7504 | air | asphere |
| 20 | -58.498 | 3.3 | 1.49345/58 | asphere |
| 21 | 210 | 0 | 1.44712 | cooling liquid |
| 22 | infinity | 3.24 | 1.44712 | cooling liquid |
| 23 | infinity | 0.9 | 1.51877 | polarizer plate |
| 24 | infinity | 5.5 | 1.44712 | cooling liquid |
| 25 | infinity | 4.1 | 1.46624 | panel |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 13.473834 | 8.8550696E-06 | -5.7664913E-09 | 2.9296661E-12 | -7.8309191E-16 |
| 2 | 4.2982702 | 8.1290164E-06 | -5.3926748E-09 | 9.480099E-13 | -3.0769234E-16 |
| 18 | -477.9082 | -2.0262712E-05 | 1.0108995E-08 | 9.7495111E-12 | -8.7215662E-15 |
| 19 | 0.64989954 | 5.5940936E-06 | 1.5675433E-08 | -1.7502264E-11 | 1.4562672E-14 |
| 20 | 2.4816351 | 4.3202701E-05 | -5.4082587E-08 | 3.5894315E-11 | -1.2801643E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.854 | mm | 0.0874 | printed | Table 14 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is printed from the screen to the panel, and a radius is positive in the patent if its
  center lies on the side of the screen. Here a radius is positive if its center lies on the side of
  the panel, so all radii and all aspheric terms have the other sign.
- The cooling liquid touches the last lens: the printed focal length follows only in this way. The
  liquid is entered as a layer of thickness 0 in front of the flat surface 22 of the table.
- The printed length of the lens (160.24) is 1 mm less than the sum of the table. The focal length
  and the focus fit the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
