# Wide projection lens for a liquid crystal television, 21.9 mm, F/1.5, table 13

- lens: US6124979A/table-13
- source: US6124979A
- example: Table 13, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 21.85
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
| 1 | 66.415 | 4.55 | 1.49345/58 | asphere |
| 2 | 38 | 11.14 | air | asphere |
| 3 | 75 | 3 | 1.51877/64.2 |  |
| 4 | 25.84 | 6.15 | air |  |
| 5 | 36.21 | 3 | 1.51877/64.2 |  |
| 6 | 20.5 | 11.51 | air |  |
| 7 | -88.188 | 2.7 | 1.51877/64.2 |  |
| 8 | 3000 | 0.16 | air |  |
| 9 | 42.91 | 5.7 | 1.85530/23.8 |  |
| 10 | -483 | 3.3 | air |  |
| 11 | -284.78 | 3.5 | 1.83945/37.3 |  |
| 12 | -40.35 | 8.42 | air |  |
| 13 | -25.614 | 3 | 1.85530/23.8 |  |
| 14 | 31.07 | 18.5 | 1.69988/55.5 |  |
| 15 | -34.944 | 10 | air |  |
| 16 | 52.48 | 18 | 1.62293/60.3 |  |
| 17 | -95 | 10.8 | air |  |
| 18 | 234.02 | 5.7 | 1.49345/58 | asphere |
| 19 | -41.086 | 6.86 | air | asphere |
| 20 | -70 | 3.3 | 1.49345/58 | asphere |
| 21 | 500 | 0 | 1.44712 | cooling liquid |
| 22 | infinity | 6.5 | 1.44712 | cooling liquid |
| 23 | infinity | 1.6 | 1.51877 | polarizer plate |
| 24 | infinity | 6 | 1.44712 | cooling liquid |
| 25 | infinity | 4.1 | 1.46624 | panel |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.6575909 | 4.1854855E-06 | 1.3889917E-08 | -2.6624258E-11 | 1.5851795E-14 |
| 2 | 1.25 | -1.8068249E-06 | 3.2344776E-08 | -8.1783483E-11 | 5.098478E-14 |
| 18 | -174.7652 | -1.276181E-05 | 2.8453741E-08 | -6.6053801E-11 | 4.03735E-14 |
| 19 | 0.3875325 | 1.9202213E-05 | 5.6344049E-09 | -5.5729268E-11 | 3.864189E-14 |
| 20 | 3.5862026 | 4.6143614E-05 | -9.1098741E-08 | 1.1338692E-10 | -8.2068196E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.85 | mm | 0.0874 | printed | Table 14 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is printed from the screen to the panel, and a radius is positive in the patent if its
  center lies on the side of the screen. Here a radius is positive if its center lies on the side of
  the panel, so all radii and all aspheric terms have the other sign.
- The cooling liquid touches the last lens: the printed focal length follows only in this way. The
  liquid is entered as a layer of thickness 0 in front of the flat surface 22 of the table.
- Radius 4: 25.84 is used, the text has -25.860. US6299313B1 and US6542308B2, two patents with the
  same table, print -25.840. With it the second lens has a focal length of -77.6, which is the
  printed one (Tables 15 and 14), and the whole lens has 21.8505 instead of 21.857 (printed
  21.850).
- The table was read by an AI from the text of the patent and traced before it was taken.
