# Projection lens for a rear projection television, F/1.5

- lens: US6894729B2/table-1
- source: US6894729B2
- example: Table 1
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 21.74
- f_number: 1.5
- half_field_deg: 44.3
- wavelength_um: 0.555
- reading: AI

## Description

A very wide projection lens by Hitachi for a rear projection set. It throws the picture of a 1.6
inch liquid crystal panel onto a 50 inch screen only 65 cm away. The panel is cooled by a liquid
that touches the last lens. The three plastic lenses are aspheric. The screen is on the left of the
table, so the light really runs the other way.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 555 nm. The Abbe number is the one of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The object is the screen.

## System

- Object at a distance of 650 from surface 1.
- Stop: not given. Use surface 13. No expected value depends on it.
- F-number 1.5 (focal length divided by entrance pupil diameter).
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
| 13 | -30 | 3 | 1.85306/23.8 |  |
| 14 | 31.07 | 17 | 1.69910/55.5 |  |
| 15 | -45.587 | 1.4614 | air |  |
| 16 | 52.183 | 18 | 1.62229/60.3 |  |
| 17 | -87.592 | 12.604 | air |  |
| 18 | 175 | 5.7 | 1.49291/58.0 | asphere |
| 19 | -39.235 | 6.6893 | air | asphere |
| 20 | -70 | 5.1 | 1.49291/58.0 | asphere |
| 21 | 500 | 0 | 1.44671 | cooling liquid |
| 22 | infinity | 8 | 1.44671 |  |
| 23 | infinity | 1.6 | 1.51827 |  |
| 24 | infinity | 6 | 1.44671 |  |
| 25 | infinity | 4.1 | 1.46579 |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.66671 | 9.056717E-06 | -6.141192E-09 | 1.298421E-12 | 7.969922E-16 |
| 2 | 0.5 | 9.701383E-06 | -4.700787E-09 | -1.107547E-11 | 8.904763E-15 |
| 18 | -45.3169 | -1.7912986E-05 | 2.3356823E-09 | 5.267746E-11 | -5.079977E-14 |
| 19 | 0.598261 | 1.267814E-05 | 2.0820712E-09 | 2.594471E-11 | -1.146374E-14 |
| 20 | 4.485518 | 3.756551E-05 | -4.0091649E-08 | 2.422088E-11 | 3.862568E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.740 | mm | 0.087 | printed | table 4, "full system" |

## Printed but not compared

- Focal lengths of the single lenses. See [text.md](../text.md).

## Notes

- The patent counts a radius as positive if its center lies on the side of the screen. All radii and
  the terms A4 to A10 have the other sign here.
- Stop: the table does not mark one.
- Aperture: the text gives an F-number of about 1.5.
- The refractive indexes are printed for 555 nm, the Abbe numbers for the d line.
- The formula of the aspheres is missing in the text. With K as the usual conic constant the lenses
  of tables 1 and 2 are sharp from the axis to the corner; with 1+K they are not.
- Surface 21 touches the cooling liquid. The liquid is row 21 and row 22 together.
- The table was read by an AI from the text of the patent and traced before it was taken.
