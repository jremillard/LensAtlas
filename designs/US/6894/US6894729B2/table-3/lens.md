# Projection lens for a rear projection television, F/1.5

- lens: US6894729B2/table-3
- source: US6894729B2
- example: Table 3
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 21.859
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
| 1 | 66.415 | 4.55 | 1.49291/58.0 | asphere |
| 2 | 38 | 11.14 | air | asphere |
| 3 | 75 | 3 | 1.51827/64.2 |  |
| 4 | 25.84 | 6.15 | air |  |
| 5 | 36.21 | 3 | 1.51827/64.2 |  |
| 6 | 20.5 | 11.51 | air |  |
| 7 | -88.188 | 2.7 | 1.51827/64.2 |  |
| 8 | 3000 | 0.16 | air |  |
| 9 | 42.91 | 5.7 | 1.85306/23.8 |  |
| 10 | -483 | 3.3 | air |  |
| 11 | -284.78 | 3.5 | 1.83805/37.3 |  |
| 12 | -40.35 | 8.42 | air |  |
| 13 | -25.614 | 3 | 1.85306/23.8 |  |
| 14 | 31.07 | 18.5 | 1.69910/55.5 |  |
| 15 | -34.944 | 10 | air |  |
| 16 | 52.48 | 18 | 1.62229/60.3 |  |
| 17 | -95 | 10.8 | air |  |
| 18 | 234.02 | 5.7 | 1.49291/58.0 | asphere |
| 19 | -41.086 | 6.86 | air | asphere |
| 20 | -70 | 3.3 | 1.49291/58.0 | asphere |
| 21 | 500 | 0 | 1.44671 | cooling liquid |
| 22 | infinity | 6.5 | 1.44671 |  |
| 23 | infinity | 1.6 | 1.51827 |  |
| 24 | infinity | 6 | 1.44671 |  |
| 25 | infinity | 4.1 | 1.46579 |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.65759 | 4.185486E-06 | 1.388992E-08 | -2.662426E-11 | 1.58518E-14 |
| 2 | 1.25 | -1.806825E-06 | 3.234478E-08 | -8.178348E-11 | 5.098478E-14 |
| 18 | -174.7652 | -1.276181E-05 | 2.845374E-08 | -6.60538E-11 | 4.03735E-14 |
| 19 | 0.3875325 | 1.920221E-05 | 5.634405E-09 | -5.572927E-11 | 3.864189E-14 |
| 20 | 3.5862026 | 4.614361E-05 | -9.109874E-08 | 1.133869E-10 | -8.206802E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.859 | mm | 0.0874 | printed | table 4, "full system" |

## Printed but not compared

- Focal lengths of the single lenses. See [text.md](../text.md).

## Notes

- Misprint: the term A4 (AE) of surface 1 is printed as 4.185486E-6. It has lost its minus sign. As
  printed, the picture outside the axis is blurred by several mm; with the minus sign (as in tables
  1 and 2) all picture points are sharp to about 0.02 mm.
- The patent counts a radius as positive if its center lies on the side of the screen. All radii and
  the terms A4 to A10 have the other sign here.
- Stop: the table does not mark one.
- Aperture: the text gives an F-number of about 1.5.
- The refractive indexes are printed for 555 nm, the Abbe numbers for the d line.
- The formula of the aspheres is missing in the text. With K as the usual conic constant the lenses
  of tables 1 and 2 are sharp from the axis to the corner; with 1+K they are not.
- Surface 21 touches the cooling liquid. The liquid is row 21 and row 22 together.
- The table was read by an AI from the text of the patent and traced before it was taken.
