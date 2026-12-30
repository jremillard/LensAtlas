# Document scanner lens with a face that changes along the sensor line, f/6.4, fifth embodiment

- lens: US6801375B2/embodiment-5
- source: US6801375B2
- example: Fifth numerical embodiment, in text.md
- type: scanner lens
- elements: 6
- surfaces: sphere, even asphere, toroid
- materials: model glass
- configurations: 1
- object: finite
- f_number: 6.4
- half_field_deg: 33.2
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

- Object at a distance of 232.882 from surface 1.
- Stop: surface 5.
- F-number 6.4 (focal length divided by entrance pupil diameter).
- Half field: 33.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.695 | 3.25 | 1.697 / 55.5 |  |
| 2 | 56.701 | 1.08 | air |  |
| 3 | -100.21 | 4.75 | 1.689 / 31.1 |  |
| 4 | 57.374 | 1.65 | air |  |
| 5 | infinity | 1.49 | air | stop |
| 6 | 37.151 | 11.34 | 1.772 / 49.6 |  |
| 7 | -31.297 | 0.2 | air |  |
| 8 | -28.245 | 7.13 | 1.762 / 26.5 |  |
| 9 | -51.668 | 7.06 | air |  |
| 10 | -14.784 | 2 | 1.603 / 38.0 |  |
| 11 | -28.408 | 2.53 | air |  |
| 12 | -403.261 | 2 | 1.530 / 55.8 | asphere |
| 13 | -103.065 | 4 | air | asphere |
| 14 | infinity | 1 | 1.516 / 64.1 |  |
| 15 | infinity | 16.56049 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 144.4 | -1.355E-05 | 3.538E-09 | -2.282E-11 | 1.157E-13 |
| 13 | 16.44 | -4.187E-06 | -3.456E-09 | -1.434E-11 | 1.036E-13 |

Radius across the sensor line:

| surface | D2 | D4 | D6 | D8 | D10 | Kx | X4 | X6 | X8 | X10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 12 | -0.003779 | 1.007E-06 | 1.623E-08 | -2.343E-11 | 3.05E-14 | -3260 | -0.0006393 | -0.0007873 | 0.0003526 | 4.903E-05 |
| 13 | 0.01349 | -9.728E-05 | 7.482E-07 | 1.759E-09 | 1.588E-11 | -1231 | -0.001315 | 0.0002242 | -0.0003861 | 0.0002798 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 42.1 | mm | 0.168 | printed | Fifth numerical embodiment, fe |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: calculated from the printed magnification -0.22. The paper lies there.
- Field: the printed half angle. Aperture: printed F-number.
- The two faces with changing radius have the same radius in both planes at the middle, so the lens
  is round there. Away from the middle they are bent differently along and across the sensor line.
- Check: rays were traced in space through these faces, at 0, 50, 70, 85 and 100 % of the field and
  80 % of the aperture. They meet within about 0.02 mm both along and across the line.
- Coordinates of the patent: y is along the sensor line (main scanning direction), z across it. Here
  the second one is called x.
- The table was read by an AI from the text of the patent and traced before it was taken.
