# Document scanner lens with a face that changes along the sensor line, f/4.5, first embodiment

- lens: US6801375B2/embodiment-1
- source: US6801375B2
- example: First numerical embodiment, in text.md
- type: scanner lens
- elements: 6
- surfaces: sphere, even asphere, toroid
- materials: model glass
- configurations: 1
- object: finite
- f_number: 4.5
- half_field_deg: 28.8
- magnification: -0.255
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Canon for a flat-bed document scanner. It makes a small picture of one line of the paper
on a line sensor. One thin plastic lens near the sensor has two faces that are not round: their
bending across the line changes along the line. This removes the astigmatism that small wide lenses
usually have, so the scanner can be thin.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- y is along the sensor line, x across it. Surfaces 12 and 13: along the line the profile is the
  asphere of the table, with r = y. Across the line the face is z = x²/r(y) / (1 + sqrt(1 - (1+Kx)
  x²/r(y)²)) + X4 x⁴ + X6 x⁶ + X8 x⁸ + X10 x¹⁰, added to that profile, with r(y) = r (1 + D2 y² + D4
  y⁴ + D6 y⁶ + D8 y⁸ + D10 y¹⁰) and r the printed radius.

## System

- Object at a distance of 204.361 from surface 1.
- Stop: surface 5.
- F-number 4.5 (focal length divided by entrance pupil diameter).
- Half field: 28.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.651 | 3.38 | 1.697 / 55.5 |  |
| 2 | 31.955 | 0.86 | air |  |
| 3 | -101.217 | 3.14 | 1.689 / 31.1 |  |
| 4 | 45.191 | 0.63 | air |  |
| 5 | infinity | 1.32 | air | stop |
| 6 | 32.724 | 7.11 | 1.772 / 49.6 |  |
| 7 | -32.724 | 0.5 | air |  |
| 8 | -22.157 | 5.59 | 1.762 / 26.5 |  |
| 9 | -34.314 | 6.51 | air |  |
| 10 | -11.55 | 2.29 | 1.603 / 38.0 |  |
| 11 | -19.197 | 2.49 | air |  |
| 12 | -229.083 | 2.27 | 1.530 / 55.8 | asphere |
| 13 | -97.901 | 5 | air | asphere |
| 14 | infinity | 0.8 | 1.516 / 64.1 |  |
| 15 | infinity | 2.5 | air |  |
| 16 | infinity | 0.7 | 1.516 / 64.1 |  |
| 17 | infinity | 16.32258 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 76.16 | -3.253E-05 | 3.432E-08 | -3.091E-10 | 9.957E-13 |
| 13 | 24.07 | -1.912E-05 | 2.048E-08 | -1.976E-10 | 6.418E-13 |

Radius across the sensor line:

| surface | D2 | D4 | D6 | D8 | D10 | Kx | X4 | X6 | X8 | X10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 12 | -0.002385 | -1.216E-05 | 4.709E-08 | 8.145E-10 | -3.131E-12 | -2445 | -0.0001685 | 4.901E-07 | -4.495E-06 | -1.614E-08 |
| 13 | 0.005834 | 0.0001187 | -1.571E-06 | 9.03E-09 | -3.228E-12 | -327.8 | -0.0002069 | 8.762E-07 | -5.882E-06 | 1.506E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 41.1 | mm | 0.3 | printed | First numerical embodiment, fe |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: calculated from the printed magnification -0.255. The paper lies there.
- Field: the printed half angle. Aperture: printed F-number.
- The two faces with changing radius have the same radius in both planes at the middle, so the lens
  is round there. Away from the middle they are bent differently along and across the sensor line.
- Check: rays were traced in space through these faces, at 0, 50, 70, 85 and 100 % of the field and
  80 % of the aperture. They meet within about 0.02 mm both along and across the line.
- Coordinates of the patent: y is along the sensor line (main scanning direction), z across it. Here
  the second one is called x.
- The table was read by an AI from the text of the patent and traced before it was taken.
