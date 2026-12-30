# Wide projection lens for a liquid crystal television, 21.8 mm, F/1.5, table 12

- lens: US6124979A/table-12
- source: US6124979A
- example: Table 12, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 21.833
- f_number: 1.5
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
| 1 | 71.369 | 4.55 | 1.49345/58 | asphere |
| 2 | 39.262 | 12.589 | air | asphere |
| 3 | 75 | 3 | 1.51877/64.2 |  |
| 4 | 25.86 | 7.447 | air |  |
| 5 | 36.316 | 3 | 1.51877/64.2 |  |
| 6 | 20.5 | 11.155 | air |  |
| 7 | -99.227 | 2.7 | 1.51877/64.2 |  |
| 8 | 392.03 | 0.1949 | air |  |
| 9 | 42.9 | 5.7 | 1.85530/23.8 |  |
| 10 | -486.55 | 3.3 | air |  |
| 11 | -286.27 | 4.9 | 1.83945/37.3 |  |
| 12 | -39.499 | 8.422 | air |  |
| 13 | -25.6 | 3 | 1.85530/23.8 |  |
| 14 | 31 | 18.5 | 1.69988/55.5 |  |
| 15 | -34.9 | 10.2 | air |  |
| 16 | 56.144 | 17.5 | 1.62293/60.3 |  |
| 17 | -89.5 | 12.553 | air |  |
| 18 | 240 | 5.7 | 1.49345/58 | asphere |
| 19 | -42.5 | 6.8 | air | asphere |
| 20 | -70 | 3.3 | 1.49345/58 | asphere |
| 21 | 500 | 0 | 1.44712 | cooling liquid |
| 22 | infinity | 6.5 | 1.44712 | cooling liquid |
| 23 | infinity | 0.9 | 1.51877 | polarizer plate |
| 24 | infinity | 6.7 | 1.44712 | cooling liquid |
| 25 | infinity | 4.1 | 1.46624 | panel |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.2879517E-06 | 8.7639087E-09 | -2.2719882E-11 | 1.4269029E-14 |
| 2 | 1.3 | 1.6894583E-06 | 2.9198524E-08 | -8.5027443E-11 | 5.7101296E-14 |
| 18 | 0 | -1.5585945E-05 | 3.1659045E-08 | -7.1145922E-11 | 4.4500651E-14 |
| 19 | 0 | 1.7234284E-05 | 9.665686E-10 | -5.0980983E-11 | 3.7221772E-14 |
| 20 | 0 | 4.4669563E-05 | -9.5786334E-08 | 1.2278345E-10 | -9.0550289E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.833 | mm | 0.0873 | printed | Table 14 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is printed from the screen to the panel, and a radius is positive in the patent if its
  center lies on the side of the screen. Here a radius is positive if its center lies on the side of
  the panel, so all radii and all aspheric terms have the other sign.
- The cooling liquid touches the last lens: the printed focal length follows only in this way. The
  liquid is entered as a layer of thickness 0 in front of the flat surface 22 of the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
