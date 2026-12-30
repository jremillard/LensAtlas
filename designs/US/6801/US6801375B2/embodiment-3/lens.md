# Document scanner lens with a face that changes along the sensor line, f/5.5, third embodiment

- lens: US6801375B2/embodiment-3
- source: US6801375B2
- example: Third numerical embodiment, in text.md
- type: scanner lens
- elements: 5
- surfaces: sphere, even asphere, toroid
- materials: model glass
- configurations: 1
- object: finite
- f_number: 5.5
- half_field_deg: 31.8
- magnification: -0.125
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
- y is along the sensor line, x across it. Surfaces 10 and 11: along the line the profile is the
  asphere of the table, with r = y. Across the line the face is z = x²/r(y) / (1 + sqrt(1 - (1+Kx)
  x²/r(y)²)) + X4 x⁴ + X6 x⁶ + X8 x⁸ + X10 x¹⁰, added to that profile, with r(y) = r (1 + D2 y² + D4
  y⁴ + D6 y⁶ + D8 y⁸ + D10 y¹⁰) and r the printed radius.

## System

- Object at a distance of 179.556 from surface 1.
- Stop: surface 5.
- F-number 5.5 (focal length divided by entrance pupil diameter).
- Half field: 31.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.31 | 2.81 | 1.755 / 52.3 |  |
| 2 | -433.741 | 0.34 | air |  |
| 3 | -24.902 | 1.99 | 1.689 / 31.1 |  |
| 4 | 10.16 | 0.44 | air |  |
| 5 | infinity | 0.99 | air | stop |
| 6 | 21.976 | 5.79 | 1.788 / 47.4 |  |
| 7 | -14.606 | 6.6 | air |  |
| 8 | -9.585 | 2.06 | 1.699 / 30.1 |  |
| 9 | -22.434 | 2 | air |  |
| 10 | -116.983 | 3 | 1.530 / 55.8 | asphere |
| 11 | -70.394 | 1.3 | air | asphere |
| 12 | infinity | 0.7 | 1.516 / 64.1 |  |
| 13 | infinity | 1.541783 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 90.1 | 5.157E-05 | 8.533E-08 | -1.225E-09 |
| 11 | -52.63 | 5.122E-05 | 1.392E-07 | -1.327E-09 |

Radius across the sensor line:

| surface | D2 | D4 | D6 | D8 | D10 | Kx | X4 | X6 | X8 | X10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 10 | -0.01412 | 5.53E-06 | -4.512E-07 | 2.728E-08 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | 0.5075 | 0.0009082 | -5.345E-05 | 1.201E-07 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.9 | mm | 0.08 | printed | Third numerical embodiment, fe |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: calculated from the printed magnification -0.125. The paper lies there.
- Field: the printed half angle. Aperture: printed F-number.
- The two faces with changing radius have the same radius in both planes at the middle, so the lens
  is round there. Away from the middle they are bent differently along and across the sensor line.
- Check: rays were traced in space through these faces, at 0, 50, 70, 85 and 100 % of the field and
  80 % of the aperture. They meet within about 0.02 mm both along and across the line.
- Coordinates of the patent: y is along the sensor line (main scanning direction), z across it. Here
  the second one is called x.
- The table was read by an AI from the text of the patent and traced before it was taken.
