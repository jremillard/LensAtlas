# Wide projection lens for a liquid crystal television, 19.8 mm, F/1.38, table 8

- lens: US6124979A/table-8
- source: US6124979A
- example: Table 8, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 19.779
- f_number: 1.38
- half_field_deg: 47.35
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

- Object at a distance of 580 from surface 1.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 154.96 | 4.55 | 1.49345/58 | asphere |
| 2 | 70 | 10.5 | air | asphere |
| 3 | 68.79 | 3 | 1.51877/64.2 |  |
| 4 | 25 | 22.6 | air |  |
| 5 | 28.982 | 3 | 1.51877/64.2 |  |
| 6 | 20.961 | 15.302 | air |  |
| 7 | -62.128 | 3 | 1.51877/64.2 |  |
| 8 | 320.69 | 1.9 | air |  |
| 9 | 43.112 | 6.2 | 1.85530/23.8 |  |
| 10 | -135 | 6.074 | air |  |
| 11 | -350 | 5.4 | 1.83945/37.3 |  |
| 12 | -50.732 | 6.4161 | air |  |
| 13 | -27.5 | 3 | 1.85530/23.8 |  |
| 14 | 31 | 17 | 1.69988/55.5 |  |
| 15 | -40.57 | 4.8381 | air |  |
| 16 | 43.851 | 17.5 | 1.62293/60.3 |  |
| 17 | -175 | 6.9398 | air |  |
| 18 | 420.82 | 8.7 | 1.49345/58 | asphere |
| 19 | -39 | 9.0698 | air | asphere |
| 20 | -49 | 3.3 | 1.49345/58 | asphere |
| 21 | 210 | 0 | 1.44712 | cooling liquid |
| 22 | infinity | 12.6 | 1.44712 | cooling liquid |
| 23 | infinity | 1.1 | 1.53994 | panel |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 13.073359 | 8.4122912E-06 | -3.729042E-09 | 1.557032E-12 | -2.5313516E-16 |
| 2 | 1.8908005 | 7.5619955E-06 | -1.5145989E-09 | -1.8010532E-12 | 3.832714E-16 |
| 18 | -342.69482 | -1.572138E-05 | 1.3305602E-08 | 5.9943478E-14 | -2.8583089E-15 |
| 19 | 0.01684093 | 1.0722081E-05 | 3.6147234E-09 | -5.1139067E-12 | 4.6122672E-15 |
| 20 | -25.722656 | 2.9601753E-05 | -4.8327767E-08 | 5.6930335E-11 | -4.6567872E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.779 | mm | 0.0791 | printed | Table 14 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is printed from the screen to the panel, and a radius is positive in the patent if its
  center lies on the side of the screen. Here a radius is positive if its center lies on the side of
  the panel, so all radii and all aspheric terms have the other sign.
- The cooling liquid touches the last lens: the printed focal length follows only in this way. The
  liquid is entered as a layer of thickness 0 in front of the flat surface 22 of the table.
- Three misprints are corrected. Radius 11: the sign is turned round, with -350 the sixth lens has a
  focal length of 53.1 instead of the printed 70.1 (Table 17). Radius 14: -31.0 for -30.0, from the
  printed power of the seventh and eighth lens (-83.51). Thickness 10: 6.074 for 6.723, from the
  printed length of the lens (171.99, the table adds up to 172.64). With these three the focal
  length is 19.780 (printed 19.779) and the light on the axis meets.
- Edge of the field: at the full angle the lower rays pass the first surface farther out than its
  formula reaches (40 mm), so the outermost bundle is cut. Up to 43 degrees the light meets within
  0.01 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
