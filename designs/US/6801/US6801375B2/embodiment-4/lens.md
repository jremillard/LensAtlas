# Document scanner lens with a face that changes along the sensor line, f/4.5, fourth embodiment

- lens: US6801375B2/embodiment-4
- source: US6801375B2
- example: Fourth numerical embodiment, in text.md
- type: scanner lens
- elements: 6
- surfaces: sphere, even asphere, toroid
- materials: model glass
- configurations: 1
- object: finite
- f_number: 4.5
- half_field_deg: 29.2
- magnification: -0.22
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

- Object at a distance of 274.364 from surface 1.
- Stop: surface 5.
- F-number 4.5 (focal length divided by entrance pupil diameter).
- Half field: 29.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.655 | 3.38 | 1.697 / 55.5 |  |
| 2 | 51.121 | 1.33 | air |  |
| 3 | -112.527 | 5.14 | 1.689 / 31.1 |  |
| 4 | 69.525 | 0.9 | air |  |
| 5 | infinity | 1.67 | air | stop |
| 6 | 43.55 | 10.86 | 1.772 / 49.6 |  |
| 7 | -37.653 | 0.51 | air |  |
| 8 | -28.482 | 8.08 | 1.762 / 26.5 |  |
| 9 | -47.491 | 8.45 | air |  |
| 10 | -15.789 | 1.98 | 1.603 / 38.0 |  |
| 11 | -27.399 | 3.92 | air |  |
| 12 | -460.953 | 3.49 | 1.530 / 55.8 | asphere |
| 13 | -141.26 | 4 | air | asphere |
| 14 | infinity | 1 | 1.516 / 64.1 |  |
| 15 | infinity | 19.96275 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 119.6 | -1.271E-05 | 2.204E-09 | -3.442E-11 | 3.394E-14 |
| 13 | 23.49 | -6.294E-06 | -3.283E-09 | -1.461E-11 | 1.365E-14 |

Radius across the sensor line:

| surface | D2 | D4 | D6 | D8 | D10 | Kx | X4 | X6 | X8 | X10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 12 | -0.003372 | 1.252E-06 | 1.206E-08 | -3.893E-11 | 8.515E-14 | -570.2 | -7.864E-05 | -2.289E-05 | 3.34E-07 | -2.781E-07 |
| 13 | 0.008283 | -1.474E-05 | 1.745E-07 | 2.575E-09 | -5.562E-12 | -1139 | -0.0001997 | 2.425E-06 | -8.291E-06 | 3.31E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 49.3 | mm | 0.197 | printed | Fourth numerical embodiment, fe |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- B4 of surface 12 is printed as -1.271E+05. The exponent must be -05; the rays then meet within
  0.015 mm.
- Object distance: calculated from the printed magnification -0.22. The paper lies there.
- Field: the printed half angle. Aperture: printed F-number.
- The two faces with changing radius have the same radius in both planes at the middle, so the lens
  is round there. Away from the middle they are bent differently along and across the sensor line.
- Check: rays were traced in space through these faces, at 0, 50, 70, 85 and 100 % of the field and
  80 % of the aperture. They meet within about 0.02 mm both along and across the line.
- Coordinates of the patent: y is along the sensor line (main scanning direction), z across it. Here
  the second one is called x.
- The table was read by an AI from the text of the patent and traced before it was taken.
