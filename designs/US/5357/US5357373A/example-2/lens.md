# Projection lens for a television tube, 73.4 mm, F/1

- lens: US5357373A/example-2
- source: US5357373A
- example: Experiment example 2, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 73.4
- f_number: 1.0
- half_field_deg: 34
- wavelength_um: 0.546
- reading: AI

## Description

A lens for projection television, by Pioneer, from the patent "Image projection lens". It throws the
picture of a bright one-color tube on a large screen. It has five groups with one lens each. Four
lenses are of plastic, only the strongest one is of glass. The distances are chosen so that warmth
does not blur the picture. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm), as the patent says.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 648.748 from surface 1.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34 degrees.
- Image: surface 12, sphere with the radius -350.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.3943 | 7.8 | 1.49193 / 58.04 | asphere |
| 2 | 180.9595 | 11.242 | air | asphere |
| 3 | -57.8182 | 3.5 | 1.49193 / 58.04 | asphere |
| 4 | -75.1551 | 4.47 | air | asphere |
| 5 | 74.5222 | 21.5 | 1.51680 / 64.20 |  |
| 6 | -113.1888 | 14.799 | air |  |
| 7 | -222.4125 | 7.8 | 1.49133 / 58.45 | asphere |
| 8 | -78.4494 | 28.991 | air | asphere |
| 9 | -42.6087 | 3.2 | 1.49080 / 58.18 | asphere |
| 10 | -43.3 | 8 | 1.43828 / 63.80 | cooling liquid |
| 11 | infinity | 14.1 | 1.55206 / 57.00 | glass of the tube |
| 12 | -350 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.49191E-06 | -9.86419E-10 | 1.68333E-13 | 3.73579E-17 |
| 2 | 0 | -1.29405E-06 | -1.63459E-10 | 7.96934E-13 | -2.71788E-16 |
| 3 | 0 | 7.16201E-06 | -1.90939E-09 | 3.26236E-14 | -2.520131E-17 |
| 4 | 0 | 7.62027E-06 | -3.02943E-09 | -3.79605E-14 | 1.7795E-16 |
| 7 | 0 | -1.03445E-06 | 2.00758E-10 | -1.35308E-12 | 7.00033E-16 |
| 8 | 0 | -2.08071E-07 | 1.80075E-10 | -9.79593E-13 | 5.40602E-16 |
| 9 | 0 | -2.92544E-06 | 6.28602E-10 | 5.98399E-13 | -5.26793E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 73.4 | mm | 0.37 | printed | text |
| bf | paraxial image from the last surface of the table |  | 14.1 | mm | 1.03 | printed | last distance of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: the patent prints d_0 = -598.748 mm for its aberration tables and says that it is
  the distance to the screen plus 50 mm. So the screen is 648.748 mm in front of surface 1. The
  image then lies near the printed place.
- The tube face at the end of the table is curved with a radius of -350 mm.
- Half field: the text says 34 degrees or more.
- F-number: printed as aperture ratio 1.0.
- The table was read by an AI from the text of the patent and traced before it was taken.
