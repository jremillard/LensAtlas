# Wide projection lens for a liquid crystal television, 21.9 mm, F/1.37, table 4

- lens: US6124979A/table-4
- source: US6124979A
- example: Table 4, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 21.866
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
| 2 | 135.86 | 10.416 | air | asphere |
| 3 | 64.812 | 3 | 1.51877/64.2 |  |
| 4 | 21.182 | 16 | air |  |
| 5 | 34.184 | 3 | 1.51877/64.2 |  |
| 6 | 22 | 10.385 | air |  |
| 7 | -63.791 | 2.7 | 1.51877/64.2 |  |
| 8 | 500 | 1.941 | air |  |
| 9 | 43 | 5.7 | 1.85530/23.8 |  |
| 10 | -750 | 1.4043 | air |  |
| 11 | 2500 | 4.9 | 1.83945/37.3 |  |
| 12 | -48.378 | 8.9292 | air |  |
| 13 | -27 | 3 | 1.85530/23.8 |  |
| 14 | 30.5 | 18 | 1.69988/55.5 |  |
| 15 | -38.718 | 2.855 | air |  |
| 16 | 49.773 | 17.5 | 1.62293/60.3 |  |
| 17 | -100 | 8.7491 | air |  |
| 18 | 250 | 8.7 | 1.49345/58 | asphere |
| 19 | -39 | 10.14 | air | asphere |
| 20 | -49 | 3.3 | 1.49345/58 | asphere |
| 21 | 210 | 0 | 1.44712 | cooling liquid |
| 22 | infinity | 12.85 | 1.44712 | cooling liquid |
| 23 | infinity | 0.8 | 1.46624 | panel |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 11.233818 | 8.9794621E-06 | -4.5678057E-09 | 2.6952971E-12 | -9.9702025E-16 |
| 2 | 2.5130796 | 8.9388432E-06 | -4.3735433E-09 | -2.885713E-13 | 4.5959182E-16 |
| 18 | -165.54256 | -1.6010483E-05 | 1.2817797E-08 | 4.2772799E-12 | -7.971732E-15 |
| 19 | 0.04138567 | 7.2115198E-06 | 1.1069138E-08 | -4.5322348E-12 | 1.7162394E-16 |
| 20 | -11.938299 | 3.2883123E-05 | -4.8532463E-08 | 4.6334145E-11 | -2.9198554E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.866 | mm | 0.0875 | printed | Table 14 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is printed from the screen to the panel, and a radius is positive in the patent if its
  center lies on the side of the screen. Here a radius is positive if its center lies on the side of
  the panel, so all radii and all aspheric terms have the other sign.
- The cooling liquid touches the last lens: the printed focal length follows only in this way. The
  liquid is entered as a layer of thickness 0 in front of the flat surface 22 of the table.
- Surface 18: the term A10 is taken as +7.97E-15 in the sign of the patent. The text has -7.97E-15.
  All other tables have a positive value, and with the minus sign the light at the edge of the field
  misses by 0.4 mm instead of 0.01 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
