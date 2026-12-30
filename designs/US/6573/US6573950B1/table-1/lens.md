# Wide projection lens for a liquid crystal television, 21.7 mm, table 1

- lens: US6573950B1/table-1
- source: US6573950B1
- example: Table 1, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 21.74
- half_field_deg: 44.3
- wavelength_um: 0.555
- reading: AI

## Description

A wide projection lens with eleven elements for a rear projection television set with one or three
liquid crystal panels, by Hitachi. The last lens, a cooling liquid, a polarizer and the panel touch
each other, so no reflection makes the picture gray.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 555 nm, the wavelength of the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 650 from surface 1.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 44.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.14 | 4.55 | 1.49291/58.0 | asphere |
| 2 | 37 | 10.143 | air | asphere |
| 3 | 75 | 3 | 1.51827/64.2 |  |
| 4 | 26 | 5.7 | air |  |
| 5 | 36.21 | 3 | 1.51827/64.2 |  |
| 6 | 21.3 | 13.3 | air |  |
| 7 | -325.87 | 2.7 | 1.51827/64.2 |  |
| 8 | 480 | 6.69 | air |  |
| 9 | 46.195 | 5.7 | 1.81087/25.5 |  |
| 10 | -180 | 3.4 | air |  |
| 11 | -79.108 | 3.5 | 1.83853/43.0 |  |
| 12 | -42.223 | 8.711 | air |  |
| 13 | -30 | 3 | 1.85306/23.5 |  |
| 14 | 31.07 | 17 | 1.69910/55.5 |  |
| 15 | -45.587 | 1.4614 | air |  |
| 16 | 52.183 | 18 | 1.62229/60.3 |  |
| 17 | -87.592 | 12.604 | air |  |
| 18 | 175 | 5.7 | 1.49291/58.0 | asphere |
| 19 | -39.235 | 6.6893 | air | asphere |
| 20 | -70 | 5.1 | 1.49291/58.0 | asphere |
| 21 | 500 | 0 | 1.44671 | cooling liquid |
| 22 | infinity | 8 | 1.44671 | cooling liquid |
| 23 | infinity | 1.6 | 1.51827 | polarizer plate |
| 24 | infinity | 6 | 1.44671 | cooling liquid |
| 25 | infinity | 4.1 | 1.46579 | panel |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.66671 | 9.056717E-06 | -6.141192E-09 | 1.298421E-12 | 7.969922E-16 |
| 2 | 0.5 | 9.701383E-06 | -4.700787E-09 | -1.107547E-11 | 8.994763E-15 |
| 18 | -45.3169 | -1.7912986E-05 | 2.3356823E-09 | 5.267746E-11 | -5.079977E-14 |
| 19 | 0.598261 | 1.267814E-05 | 2.0820712E-09 | 2.594471E-11 | -1.146374E-14 |
| 20 | 4.485518 | 3.756551E-05 | -4.0091649E-08 | 2.422088E-11 | 3.862568E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.74 | mm | 0.087 | printed | Table of focal lengths behind Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The half field of 44.3 degrees is told in the text for all lenses of the patent.
- The table is printed from the screen to the panel, and a radius is positive in the patent if its
  center lies on the side of the screen. Here a radius is positive if its center lies on the side of
  the panel, so all radii and all aspheric terms have the other sign.
- The cooling liquid touches the last lens: the printed focal length follows only in this way. The
  liquid is entered as a layer of thickness 0 in front of the flat surface 22 of the table.
- The patent prints no F-number for its own lenses. At F/2.5 the light on the axis meets within
  0.004 mm. It was made for a panel of 1.6 inches and a screen of 50 inches.
- Index of the ninth lens (surface 16): the text has "1362229". 1.62229 is taken, as in the other
  tables. With it the focal lengths of the lens and of the ninth element are as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
