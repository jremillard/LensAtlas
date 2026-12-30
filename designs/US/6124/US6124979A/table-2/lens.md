# Wide projection lens for a liquid crystal television, 21.9 mm, F/1.35, table 2

- lens: US6124979A/table-2
- source: US6124979A
- example: Table 2, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 21.891
- f_number: 1.35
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
| 2 | 83.094 | 13.427 | air | asphere |
| 3 | 71.1 | 3 | 1.51877/64.2 |  |
| 4 | 25.86 | 9 | air |  |
| 5 | 35.14 | 3 | 1.51877/64.2 |  |
| 6 | 20.5 | 14.604 | air |  |
| 7 | -79.136 | 2.7 | 1.51877/64.2 |  |
| 8 | 500 | 0.7176 | air |  |
| 9 | 43 | 5.7 | 1.85530/23.8 |  |
| 10 | -1000 | 1.309 | air |  |
| 11 | 2500.27 | 4.9 | 1.83945/37.3 |  |
| 12 | -49.917 | 9.431 | air |  |
| 13 | -27 | 3 | 1.85530/23.8 |  |
| 14 | 30.5 | 18 | 1.69988/55.5 |  |
| 15 | -37 | 6.114 | air |  |
| 16 | 48.6 | 17.5 | 1.62293/60.3 |  |
| 17 | -100 | 8.989 | air |  |
| 18 | 250 | 8.7 | 1.49345/58 | asphere |
| 19 | -39 | 8.795 | air | asphere |
| 20 | -49 | 3.3 | 1.49345/58 | asphere |
| 21 | 210 | 0 | 1.44712 | cooling liquid |
| 22 | infinity | 3.24 | 1.44712 | cooling liquid |
| 23 | infinity | 0.9 | 1.51877 | polarizer plate |
| 24 | infinity | 5.5 | 1.44712 | cooling liquid |
| 25 | infinity | 4.1 | 1.46624 | panel |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 8.100062 | 9.5148507E-06 | -5.5517724E-09 | 2.6105671E-12 | -9.5084573E-16 |
| 2 | 3.530663 | 9.4269508E-06 | -5.1512821E-09 | -9.4842623E-13 | 5.6889401E-16 |
| 18 | -63.095383 | -1.9257495E-05 | 1.1970556E-08 | 7.759628E-12 | -9.611232E-15 |
| 19 | 0.6470599 | 8.946924E-06 | 1.230832E-08 | -1.3320458E-11 | 1.1259568E-14 |
| 20 | 1.5147657 | 5.08002E-05 | -6.9219197E-08 | 5.3315907E-11 | -2.1057202E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.891 | mm | 0.0876 | printed | Table 14 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is printed from the screen to the panel, and a radius is positive in the patent if its
  center lies on the side of the screen. Here a radius is positive if its center lies on the side of
  the panel, so all radii and all aspheric terms have the other sign.
- The cooling liquid touches the last lens: the printed focal length follows only in this way. The
  liquid is entered as a layer of thickness 0 in front of the flat surface 22 of the table.
- Radius 3: 71.1 is taken, the text has -70.100. With 70.1 the second lens has a focal length of
  -80.86 instead of the printed -80.07 (Tables 15 and 14), and the whole lens has 21.948 instead of
  21.891. With 71.1 both fit (21.895).
- The table was read by an AI from the text of the patent and traced before it was taken.
