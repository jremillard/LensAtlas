# Rear projection lens with one aspheric mirror, 13 lens elements

- lens: US7549755B2/embodiment-2
- source: US7549755B2
- example: Table 4 and 5 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- object_field_mm: 15.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection system by Fujinon for a very flat rear projection television. 13 lens elements, one of
them aspheric, form a picture of the display in the air, and one concave aspheric mirror throws it
onto the screen at a steep angle. The screen is only 437 mm away from the mirror and the picture
reaches from 595 to 1455 mm above the axis. The rows run from the display to the screen.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 20.7 from surface 1.
- Stop: surface 15.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: object heights up to 15.5.
- Image: surface 31, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 12 | 1.835 / 43 | glass block or cover glass |
| 2 | sphere | infinity | 28.1 | 1.5168 / 64.2 | prism, glass block or cover glass |
| 3 | sphere | infinity | 6.05 | air |  |
| 4 | sphere | 135.52 | 8.933 | 1.497 / 81.6 | element 1 |
| 5 | sphere | -168.01 | 3.029 | air |  |
| 6 | sphere | 58.118 | 25 | 1.497 / 81.6 | element 2 |
| 7 | sphere | 194.513 | 15.55 | air |  |
| 8 | sphere | 59.937 | 6.893 | 1.816 / 46.6 | element 3 |
| 9 | sphere | 26.633 | 0.647 | air |  |
| 10 | sphere | 27.094 | 13.732 | 1.497 / 81.6 | element 4 |
| 11 | sphere | -26.842 | 1.5 | 1.83481 / 42.7 | element 5 |
| 12 | sphere | -100.867 | 8.956 | air |  |
| 13 | sphere | -63.962 | 3.452 | 1.72342 / 38 | element 6 |
| 14 | sphere | -35.844 | 2.542 | air |  |
| 15 | sphere | infinity | 35 | air | stop |
| 16 | sphere | -52.553 | 4 | 1.49023 / 57.5 | element 7 |
| 17 | even asphere | -79.601 | 52.391 | air |  |
| 18 | sphere | 52.802 | 10.673 | 1.6935 / 53.2 | element 8 |
| 19 | sphere | 103.392 | 23.17 | air |  |
| 20 | sphere | 40.416 | 9.348 | 1.72916 / 54.7 | element 9 |
| 21 | sphere | 72.861 | 7.032 | air |  |
| 22 | sphere | -6374.851 | 2.499 | 1.83481 / 42.7 | element 10 |
| 23 | sphere | 77.337 | 5.777 | air |  |
| 24 | sphere | 6083.087 | 2.499 | 1.83481 / 42.7 | element 11 |
| 25 | sphere | 44.282 | 12.519 | air |  |
| 26 | sphere | -149.128 | 7.482 | 1.8061 / 33.3 | element 12 |
| 27 | sphere | -55.093 | 10.622 | air |  |
| 28 | sphere | -38.907 | 2.499 | 1.48749 / 70.2 | element 13 |
| 29 | sphere | -166.069 | 354.755 | air |  |
| 30 | even asphere | infinity | -436.756 | mirror | concave mirror, surface M |
| 31 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A1 | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 17 | 0 | 0 | 0 | -3.63807E-06 | 2.57731E-07 | -7.50463E-09 | -6.9663E-11 | 2.47599E-13 | 2.01558E-14 | 3.20286E-16 | 3.86019E-18 | 6.41441E-20 | 6.385E-22 | 6.11479E-24 | 8.91812E-26 | 8.22154E-28 | 7.55509E-30 | 1.09281E-31 | 9.5787E-34 | 8.70711E-36 | 1.48242E-37 |
| 30 | 0 | -5.35756E-02 | -4.7864E-03 | 9.61032E-06 | 1.35293E-08 | -1.19432E-09 | 9.69148E-12 | 4.49304E-14 | -9.23846E-16 | 4.96501E-19 | 3.32847E-20 | 1.82219E-23 | -1.19492E-24 | 1.74427E-27 | -2.62115E-29 | 2.13601E-31 | 2.44984E-33 | -2.94144E-35 | 1.03085E-37 | -1.14907E-40 | -2.77142E-44 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| tan_theta1 | tangent of the angle between the chief ray and the axis between the last lens and the mirror | object height 15.4 mm | 0.673 |  | 0.007 | printed | Table 6 in text.md |
| tan_theta2 | tangent of the difference between the angles to the axis of the chief ray before and behind the mirror | object height 15.4 mm | 1.024 |  | 0.011 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The mirror has no base radius. Its shape is only the sum of the terms A1 to A20 of the distance
  from the axis. A1 makes a small point in the middle, which the light does not use.
- Because of A1 and A2 the mirror has no ordinary paraxial focus. The table was proven with real
  rays: they are sharp on the screen to about 1 mm for object heights from 5 to 14 mm, and land at
  595 to 1455 mm for object heights of 6.3 to 15.5 mm.
- The object heights are not printed. They were calculated backwards from the heights on the screen,
  595 to 1455 mm. For 15.4 mm the printed ratio L tan(theta 1) / Y of condition 3 comes out too,
  with L counted through the glass blocks as air.
- The patent also shows this design with extra flat mirrors that only fold the light; they are not
  in the table.
- US8029147B2 prints the same two tables.
- The table was read by an AI from the text of the patent and traced before it was taken.
