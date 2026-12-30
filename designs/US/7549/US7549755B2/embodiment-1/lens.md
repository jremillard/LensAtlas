# Rear projection lens with one aspheric mirror, 12 lens elements

- lens: US7549755B2/embodiment-1
- source: US7549755B2
- example: Table 1 and 2 in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- object_field_mm: 15.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection system by Fujinon for a very flat rear projection television. 12 lens elements form a
picture of the display in the air, and one concave aspheric mirror throws it onto the screen at a
steep angle. The screen is only 437 mm away from the mirror and the picture reaches from 595 to 1455
mm above the axis. The rows run from the display to the screen.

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
- Image: surface 29, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 12 | 1.835 / 43 | glass block or cover glass |
| 2 | sphere | infinity | 28.1 | 1.5168 / 64.2 | prism, glass block or cover glass |
| 3 | sphere | infinity | 6.05 | air |  |
| 4 | sphere | 216.766 | 6.385 | 1.497 / 81.6 | element 1 |
| 5 | sphere | -174.654 | 0.2 | air |  |
| 6 | sphere | 85.142 | 25 | 1.497 / 81.6 | element 2 |
| 7 | sphere | 536.356 | 13.589 | air |  |
| 8 | sphere | 57.628 | 24.143 | 1.816 / 46.6 | element 3 |
| 9 | sphere | 24.39 | 0.526 | air |  |
| 10 | sphere | 24.733 | 15.042 | 1.497 / 81.6 | element 4 |
| 11 | sphere | -22.404 | 1.5 | 1.83481 / 42.7 | element 5 |
| 12 | sphere | -94.551 | 5.616 | air |  |
| 13 | sphere | -45.751 | 4.169 | 1.72342 / 38 | element 6 |
| 14 | sphere | -28.843 | 5.153 | air |  |
| 15 | sphere | infinity | 120 | air | stop |
| 16 | sphere | 57.27 | 11.661 | 1.6935 / 53.2 | element 7 |
| 17 | sphere | 95.909 | 27.92 | air |  |
| 18 | sphere | 44.567 | 11.007 | 1.72916 / 54.7 | element 8 |
| 19 | sphere | 77.899 | 9.893 | air |  |
| 20 | sphere | -504.591 | 2.5 | 1.83481 / 42.7 | element 9 |
| 21 | sphere | 81.925 | 7.866 | air |  |
| 22 | sphere | -3516.739 | 2.499 | 1.83481 / 42.7 | element 10 |
| 23 | sphere | 52.379 | 14.225 | air |  |
| 24 | sphere | -130.101 | 8.49 | 1.8061 / 33.3 | element 11 |
| 25 | sphere | -55.918 | 10.007 | air |  |
| 26 | sphere | -45.259 | 2.499 | 1.48749 / 70.2 | element 12 |
| 27 | sphere | -171.028 | 355.522 | air |  |
| 28 | even asphere | infinity | -436.85 | mirror | concave mirror, surface M |
| 29 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A1 | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 28 | 0 | -5.19193E-02 | -4.73855E-03 | 9.60433E-06 | 1.34793E-08 | -1.19444E-09 | 9.69221E-12 | 4.49559E-14 | -9.23601E-16 | 4.97465E-19 | 3.3285E-20 | 1.82114E-23 | -1.19507E-24 | 1.74339E-27 | -2.62136E-29 | 2.13615E-31 | 2.45006E-33 | -2.94134E-35 | 1.03069E-37 | -1.14839E-40 | -2.78376E-44 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| tan_theta1 | tangent of the angle between the chief ray and the axis between the last lens and the mirror | object height 15.4 mm | 0.647 |  | 0.007 | printed | Table 3 in text.md |
| tan_theta2 | tangent of the difference between the angles to the axis of the chief ray before and behind the mirror | object height 15.4 mm | 1.06 |  | 0.011 | printed | Table 3 in text.md |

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
