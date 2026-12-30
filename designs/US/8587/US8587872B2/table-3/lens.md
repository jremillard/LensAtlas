# Small projection lens, 9.50 mm

- lens: US8587872B2/table-3
- source: US8587872B2
- example: Tables 3 and 4, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A short lens for pocket projectors by Young Optics, traced from the screen to the light valve.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.689353 | 0.75 | 1.531717 / 48.84072 | element 1 |
| 2 | 15.429133 | 0.828995 | air |  |
| 3 | -5.684862 | 1.470203 | 1.809979 / 40.94819 | element 2, asphere |
| 4 | -4.381142 | 0.1 | air | asphere |
| 5 | 4.061052 | 2.238399 | 1.6779 / 54.88744 | element 3, asphere |
| 6 | -26.623482 | -0.184656 | air | asphere |
| 7 | infinity | 0.319376 | air | stop |
| 8 | 7.235668 | 0.915041 | 1.92286 / 18.89691 | element 4 |
| 9 | 3.338229 | 7.655171 | air |  |
| 10 | -20 | 1.404481 | 1.53116 / 56.04383 | element 5, asphere |
| 11 | -6.011043 | 0.1 | air | asphere |
| 12 | -50 | 2 | 1.799516 / 42.22501 | element 6 |
| 13 | -11.153957 | 0.1 | air |  |
| 14 | infinity | 0.4 | 1.508469 / 61.1878 | cover glass |
| 15 | infinity | 0.306 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 5.03E-03 | -5.61E-04 | 8.61E-05 | -2.19E-06 | -3.62E-08 |
| 4 | 0 | 1.88E-03 | -7.85E-05 | 3.64E-05 | -2.35E-06 | 1.74E-07 |
| 5 | 0 | -3.44E-03 | -3.99E-05 | 1.21E-05 | -2.1E-06 | 9.21E-08 |
| 6 | 0 | -2.79E-03 | 1.41E-04 | 3.85E-06 | -1.29E-06 | 8.79E-08 |
| 10 | 19.015831 | -4.87E-04 | -4.16E-05 | 6.38E-07 | 3.32E-07 | -4.22E-09 |
| 11 | -9.757112 | -6.74E-04 | -1.84E-05 | 3.15E-07 | 3.27E-08 | 4.92E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| im | paraxial image distance from the last surface |  | 0.306 | mm | 0.12 | printed | last thickness; the paraxial place for a screen at infinity |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length and no F-number for this lens. The focal length of the table is
  9.501 mm.
- The distance of the screen is not given, so the file has the screen at infinity. A screen at about
  0.9 m would put the image exactly on the printed plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
