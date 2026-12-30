# Projection system with a curved mirror, 6 lenses, f/2

- lens: US10824059B2/example-6
- source: US10824059B2
- example: Example 6, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 2.86
- f_number: 2
- half_field_deg: 72
- numerical_aperture: 0.25
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a screen very close to the projector, by Seiko Epson, from the patent
"Projection system and projection-type image display apparatus". 6 lenses make a real image of the
display inside. A curved mirror behind them enlarges it on the screen, about 101 to 170 times. 7
surfaces are aspheric. All faces share one axis; only one half of the field is used. The table gives
3 screen distances.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 6.06 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.25.
- Fields, object height in mm as (x, y): (0, 2.8), (0, 5.7), (0, 8.5).
- Image: the screen, at the last thickness.

| position | d10 | d12 | d14 | d15 |
|---|---|---|---|---|
| 1 | 26.68 | 5.155 | 140.724 | -376.756 |
| 2 | 26.134 | 5.202 | 141.225 | -305.86 |
| 3 | 27.486 | 5.118 | 139.956 | -503.928 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 22.92 | 1.51633 / 64.1 | plane plate |
| 2 | sphere | infinity | 1 | air |  |
| 3 | even asphere | 19.65 | 9 | 1.61881 / 63.9 |  |
| 4 | even asphere | -21.338 | 1.729 | air |  |
| 5 | sphere | -24.111 | 1 | 2.00069 / 25.5 |  |
| 6 | sphere | -61.886 | 20.002 | air |  |
| 7 | sphere | infinity | 3 | air | stop |
| 8 | sphere | -27.009 | 4 | 1.59551 / 39.2 |  |
| 9 | sphere | -10.097 | 1 | 2.001 / 29.1 |  |
| 10 | sphere | -14.448 | d10 | air |  |
| 11 | even asphere | 42.699 | 4 | 1.53116 / 56.0 |  |
| 12 | even asphere | -49.865 | d12 | air |  |
| 13 | even asphere | 1178.074 | 2 | 1.53116 / 56.0 |  |
| 14 | even asphere | 19.155 | d14 | air |  |
| 15 | even asphere | -33.31 | d15 | mirror |  |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -6.8964E-06 | 0 | 1.1594E-08 | 0 | -4.5818E-12 | 3.2041E-13 | 0 | 0 |
| 4 | 0 | 0 | 4.137E-05 | 0 | 1.3996E-08 | 0 | 0 | 0 | 0 | 0 |
| 11 | 0 | 0 | -1.8207E-04 | 0 | -1.7112E-07 | 0 | 3.5106E-09 | -2.4709E-12 | 0 | 0 |
| 12 | 0 | 0 | -1.7074E-04 | 0 | 7.9482E-07 | 0 | -3.4158E-09 | 1.2368E-11 | 0 | 0 |
| 13 | -1 | 1.387E-05 | 2.9341E-05 | 4.3396E-07 | 3.4114E-07 | 1.2704E-09 | -5.0653E-09 | 1.8614E-11 | -2.5474E-14 | 0 |
| 14 | 0 | 0 | -1.7758E-05 | 0 | -4.8134E-07 | 0 | 1.0297E-09 | 1.7032E-13 | -3.9102E-15 | 0 |
| 15 | -2.36678 | -1.6949E-05 | 1.9216E-07 | -5.983E-08 | 1.2839E-09 | -1.0566E-11 | 1.0607E-13 | -7.2515E-18 | -2.6254E-20 | 8.1641E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 2.86 | mm | 0.0114 | printed | Table 18 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is listed from the display to the screen, as in the patent.
- The table prints a half angle of view of 72 degrees and no size of the display. A ray that leaves
  the display parallel to the axis at a height of 8.5 mm goes to the screen at this angle, so this
  height is used as the edge of the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
