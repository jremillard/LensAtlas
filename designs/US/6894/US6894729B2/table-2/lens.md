# Projection lens for a rear projection television, F/1.5

- lens: US6894729B2/table-2
- source: US6894729B2
- example: Table 2
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 21.737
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
| 16 | 51.387 | 16 | 1.62229/60.3 |  |
| 17 | -87.592 | 12.604 | air |  |
| 18 | 175 | 5.7 | 1.49291/58.0 | asphere |
| 19 | -41.494 | 6.9564 | air | asphere |
| 20 | -70 | 4.6 | 1.49291/58.0 | asphere |
| 21 | 500 | 0 | 1.44671 | cooling liquid |
| 22 | infinity | 8 | 1.44671 |  |
| 23 | infinity | 1.6 | 1.51827 |  |
| 24 | infinity | 6 | 1.44671 |  |
| 25 | infinity | 4.1 | 1.46579 |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.91069 | 9.921107E-06 | -9.719141E-09 | 6.886507E-12 | -2.390934E-15 |
| 2 | 0.5 | 1.070129E-05 | -1.190249E-08 | 4.450229E-12 | -2.351065E-15 |
| 18 | -32.4986 | -1.806276E-05 | -2.075073E-08 | 1.004275E-10 | -8.048705E-14 |
| 19 | 1.158486 | 1.009448E-05 | -1.027012E-08 | 5.664122E-11 | -3.051688E-14 |
| 20 | 4.133819 | 3.374035E-05 | -2.746039E-08 | 3.157388E-12 | 1.159482E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.737 | mm | 0.0869 | printed | table 4, "full system" |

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
