# Wide projection lens for a liquid crystal television, 21.7 mm, table 2

- lens: US6573950B1/table-2
- source: US6573950B1
- example: Table 2, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 21.737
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
| 1 | 63.775 | 4.55 | 1.49291/58.0 | asphere |
| 2 | 39.746 | 10.143 | air | asphere |
| 3 | 70 | 3 | 1.51827/64.2 |  |
| 4 | 24.5 | 5.7 | air |  |
| 5 | 34 | 3 | 1.51827/64.2 |  |
| 6 | 21.3 | 13.3 | air |  |
| 7 | -340.06 | 2.7 | 1.51827/64.2 |  |
| 8 | 480 | 6.69 | air |  |
| 9 | 46.195 | 5.7 | 1.81087/25.5 |  |
| 10 | -180 | 3.4 | air |  |
| 11 | -79.102 | 3.5 | 1.83853/43.0 |  |
| 12 | -42.089 | 8.711 | air |  |
| 13 | -30 | 3 | 1.85306/23.8 |  |
| 14 | 31.07 | 17 | 1.69910/55.5 |  |
| 15 | -45.587 | 2.66 | air |  |
| 16 | 51.378 | 16 | 1.62229/60.3 |  |
| 17 | -87.592 | 12.604 | air |  |
| 18 | 175 | 5.7 | 1.49291/58.0 | asphere |
| 19 | -41.494 | 6.9564 | air | asphere |
| 20 | -70 | 4.6 | 1.49291/58.0 | asphere |
| 21 | 500 | 0 | 1.44671 | cooling liquid |
| 22 | infinity | 8 | 1.44671 | cooling liquid |
| 23 | infinity | 1.6 | 1.51827 | polarizer plate |
| 24 | infinity | 6 | 1.44671 | cooling liquid |
| 25 | infinity | 4.1 | 1.46579 | panel |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.91069 | 9.921107E-06 | -9.719141E-09 | 6.886507E-12 | -2.390934E-15 |
| 2 | 0.5 | 1.070129E-05 | -1.190249E-08 | 4.450229E-12 | -2.351065E-15 |
| 18 | -32.4986 | -1.806376E-05 | -2.075073E-08 | 1.004275E-10 | -8.048705E-14 |
| 19 | 1.158486 | 1.009448E-05 | -1.027012E-08 | 5.664122E-11 | -3.051688E-14 |
| 20 | 4.133819 | 3.374035E-05 | -2.746039E-08 | 3.157388E-12 | 1.159482E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.737 | mm | 0.0869 | printed | Table of focal lengths behind Table 3 |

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
- The table was read by an AI from the text of the patent and traced before it was taken.
