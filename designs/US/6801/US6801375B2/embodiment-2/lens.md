# Document scanner lens with a face that changes along the sensor line, f/5.5, second embodiment

- lens: US6801375B2/embodiment-2
- source: US6801375B2
- example: Second numerical embodiment, in text.md
- type: scanner lens
- elements: 6
- surfaces: sphere, even asphere, toroid
- materials: model glass
- configurations: 1
- object: finite
- f_number: 5.5
- half_field_deg: 29.3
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
- y is along the sensor line, x across it. Surfaces 10 and 11: along the line the profile is the
  asphere of the table, with r = y. Across the line the face is z = x²/r(y) / (1 + sqrt(1 - (1+Kx)
  x²/r(y)²)) + X4 x⁴ + X6 x⁶ + X8 x⁸ + X10 x¹⁰, added to that profile, with r(y) = r (1 + D2 y² + D4
  y⁴ + D6 y⁶ + D8 y⁸ + D10 y¹⁰) and r the printed radius.

## System

- Object at a distance of 200.525 from surface 1.
- Stop: surface 5.
- F-number 5.5 (focal length divided by entrance pupil diameter).
- Half field: 29.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.675 | 4.1 | 1.729 / 54.7 |  |
| 2 | 23.932 | 0.84 | air |  |
| 3 | -44.125 | 3.05 | 1.689 / 31.1 |  |
| 4 | 72.03 | 0.25 | air |  |
| 5 | infinity | 1.41 | air | stop |
| 6 | 28.018 | 7.21 | 1.755 / 52.3 |  |
| 7 | -22.126 | 0.45 | air |  |
| 8 | -15.184 | 3.4 | 1.762 / 26.5 |  |
| 9 | -22.194 | 7.91 | air |  |
| 10 | -14.763 | 2.06 | 1.603 / 38.0 | asphere |
| 11 | -16.766 | 1.99 | air | asphere |
| 12 | -12.824 | 1.99 | 1.530 / 55.5 |  |
| 13 | -21.836 | 2.3 | air |  |
| 14 | infinity | 0.7 | 1.516 / 64.1 |  |
| 15 | infinity | 1.3 | air |  |
| 16 | infinity | 0.7 | 1.516 / 64.1 |  |
| 17 | infinity | 20.28899 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0.1513 | -3.734E-06 | 1.465E-08 | -1.182E-09 | 1.496E-11 |
| 11 | -0.1099 | -2.358E-06 | -2.757E-08 | -2.738E-10 | 4.172E-12 |

Radius across the sensor line:

| surface | D2 | D4 | D6 | D8 | D10 | Kx | X4 | X6 | X8 | X10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 10 | -0.0003893 | -7.106E-06 | -7.588E-08 | 2.538E-10 | -4.998E-12 | -2.432 | -0.0002467 | 2.605E-06 | -1.811E-05 | -6.008E-07 |
| 11 | 0.0008403 | -3.942E-06 | 1.471E-07 | -2.219E-09 | 5.791E-12 | -17.72 | -0.0006191 | 6.919E-06 | -1.978E-05 | -1.486E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40.2 | mm | 0.161 | printed | Second numerical embodiment, fe |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- E4 of the first lengthwise-changing face (surface 10) is printed as +7.106E-06. Across the sensor
  line the rays then miss each other by 0.09 mm at the edge; with the other sign by less than 0.02
  mm, as in the other examples. The other sign is used here.
- Object distance: calculated from the printed magnification -0.255. The paper lies there.
- Field: the printed half angle. Aperture: printed F-number.
- The two faces with changing radius have the same radius in both planes at the middle, so the lens
  is round there. Away from the middle they are bent differently along and across the sensor line.
- Check: rays were traced in space through these faces, at 0, 50, 70, 85 and 100 % of the field and
  80 % of the aperture. They meet within about 0.02 mm both along and across the line.
- Coordinates of the patent: y is along the sensor line (main scanning direction), z across it. Here
  the second one is called x.
- The table was read by an AI from the text of the patent and traced before it was taken.
