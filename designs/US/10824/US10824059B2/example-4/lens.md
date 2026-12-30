# Projection system with a curved mirror, 8 lenses, f/2

- lens: US10824059B2/example-4
- source: US10824059B2
- example: Example 4, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 2.8
- f_number: 2
- half_field_deg: 72
- numerical_aperture: 0.25
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a screen very close to the projector, by Seiko Epson, from the patent
"Projection system and projection-type image display apparatus". 8 lenses make a real image of the
display inside. A curved mirror behind them enlarges it on the screen, about 102 to 171 times. 7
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
- Stop: surface 10.
- Numerical aperture at the object 0.25.
- Fields, object height in mm as (x, y): (0, 2.9), (0, 5.8), (0, 8.6).
- Image: the screen, at the last thickness.

| position | d13 | d15 | d17 | d18 |
|---|---|---|---|---|
| 1 | 8.649 | 6.889 | 71.184 | -376.756 |
| 2 | 8.3 | 7.033 | 71.389 | -306.393 |
| 3 | 8.972 | 6.725 | 71.025 | -501.541 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 22.92 | 1.51633 / 64.1 | plane plate |
| 2 | sphere | infinity | 1 | air |  |
| 3 | sphere | 17.084 | 6 | 1.497 / 81.5 |  |
| 4 | sphere | 43.4 | 0.2 | air |  |
| 5 | even asphere | 14.486 | 6.678 | 1.497 / 81.5 |  |
| 6 | even asphere | -189.534 | 5.246 | air |  |
| 7 | sphere | 21.957 | 5 | 1.497 / 81.5 |  |
| 8 | sphere | -11.622 | 1.2 | 2.001 / 29.1 |  |
| 9 | sphere | -84.761 | 4.974 | air |  |
| 10 | sphere | infinity | 6 | air | stop |
| 11 | sphere | -67.913 | 1 | 1.95375 / 32.3 |  |
| 12 | sphere | 23.369 | 3 | 1.84666 / 23.8 |  |
| 13 | sphere | -27.528 | d13 | air |  |
| 14 | even asphere | 12.017 | 2 | 1.53116 / 56.0 |  |
| 15 | even asphere | 14.944 | d15 | air |  |
| 16 | even asphere | -70.187 | 2 | 1.53116 / 56.0 |  |
| 17 | even asphere | 17.198 | d17 | air |  |
| 18 | even asphere | -32.821 | d18 | mirror |  |
| 19 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 5 | 0 | -1.6097E-05 | 3.9511E-08 | 1.1967E-10 | 1.4798E-12 | 0 | 0 |
| 6 | 0 | 6.2859E-05 | 4.8403E-08 | 9.2184E-10 | -5.6495E-12 | 0 | 0 |
| 14 | 0 | 1.0403E-04 | -3.3133E-06 | 1.3741E-09 | 0 | 0 | 0 |
| 15 | 0 | 2.9044E-04 | -5.2525E-06 | 1.4807E-08 | 0 | 0 | 0 |
| 16 | 30.60944 | 4.2739E-06 | -3.9946E-07 | 1.4408E-08 | -1.0827E-10 | 2.6614E-13 | 0 |
| 17 | 0 | -2.6911E-04 | 1.8068E-06 | -1.0467E-08 | 3.7751E-11 | -7.5006E-14 | 0 |
| 18 | -0.80891 | 2.1462E-06 | -2.0677E-09 | 1.7429E-12 | -9.6782E-16 | 2.6821E-19 | -3.0315E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 2.8 | mm | 0.0112 | printed | Table 11 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is listed from the display to the screen, as in the patent.
- The table prints a half angle of view of 72 degrees and no size of the display. A ray that leaves
  the display parallel to the axis at a height of 8.6 mm goes to the screen at this angle, so this
  height is used as the edge of the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
