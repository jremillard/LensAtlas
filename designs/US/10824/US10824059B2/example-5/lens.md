# Projection system with a curved mirror, 7 lenses, f/2.03

- lens: US10824059B2/example-5
- source: US10824059B2
- example: Example 5, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 2.87
- f_number: 2.03
- half_field_deg: 72.1
- numerical_aperture: 0.2463
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a screen very close to the projector, by Seiko Epson, from the patent
"Projection system and projection-type image display apparatus". 7 lenses make a real image of the
display inside. A curved mirror behind them enlarges it on the screen, about 100 to 168 times. 7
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
- Stop: surface 8.
- Numerical aperture at the object 0.2463.
- Fields, object height in mm as (x, y): (0, 2.8), (0, 5.7), (0, 8.5).
- Image: the screen, at the last thickness.

| position | d11 | d13 | d15 | d16 |
|---|---|---|---|---|
| 1 | 29.955 | 9.49 | 129 | -376.756 |
| 2 | 29.306 | 9.586 | 129.554 | -306.271 |
| 3 | 30.787 | 9.394 | 128.265 | -503.064 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 22.92 | 1.51633 / 64.1 | plane plate |
| 2 | sphere | infinity | 1 | air |  |
| 3 | even asphere | -36185.342 | 4 | 1.53116 / 56.0 |  |
| 4 | even asphere | -42.399 | 0.1 | air |  |
| 5 | sphere | 22.163 | 7 | 1.497 / 81.5 |  |
| 6 | sphere | -30.801 | 1.5 | 2.00069 / 25.5 |  |
| 7 | sphere | -69.549 | 24.975 | air |  |
| 8 | sphere | infinity | 3 | air | stop |
| 9 | sphere | -53.215 | 4 | 1.59551 / 39.2 |  |
| 10 | sphere | -12.839 | 1 | 2.001 / 29.1 |  |
| 11 | sphere | -18.719 | d11 | air |  |
| 12 | even asphere | 222.683 | 4 | 1.53116 / 56.0 |  |
| 13 | even asphere | -35.444 | d13 | air |  |
| 14 | even asphere | -78.648 | 2 | 1.53116 / 56.0 |  |
| 15 | even asphere | 26.33 | d15 | air |  |
| 16 | even asphere | -34.762 | d16 | mirror |  |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 1.0613E-04 | 0 | 2.3054E-07 | 0 | -9.3474E-10 | 0 | 6.8572E-12 | 0 | 0 |
| 4 | 0 | 0 | 9.2392E-05 | 0 | 4.4605E-07 | 0 | -1.2445E-09 | 0 | 1.3931E-11 | 0 | 0 |
| 12 | 0 | 0 | -1.2591E-04 | 0 | -2.0326E-07 | 0 | 4.0089E-09 | 0 | -7.0349E-12 | 0 | 0 |
| 13 | 0 | 0 | -1.0691E-04 | 0 | 1.8193E-07 | 0 | 1.1177E-09 | 0 | -3.6568E-13 | 0 | 0 |
| 14 | -1 | -2.1271E-04 | 3.9331E-05 | -1.5372E-06 | 2.4381E-07 | 1.4585E-08 | -3.1734E-09 | 5.8452E-11 | 2.0366E-12 | 0 | 0 |
| 15 | 0 | -2.021E-04 | -1.7266E-05 | 2.7738E-07 | -1.1949E-07 | 1.5406E-09 | 8.2651E-12 | -2.332E-12 | -2.1941E-13 | 2.0247E-14 | 1.8615E-16 |
| 16 | -2.51308 | -2.8104E-05 | 3.2554E-07 | -7.5845E-08 | 1.9325E-09 | -9.4264E-12 | -1.9227E-13 | 0 | 2.804E-17 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 2.87 | mm | 0.0115 | printed | Table 14 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is listed from the display to the screen, as in the patent.
- The rows A05 to A14 of the odd aspheric terms in Table 15 are printed two rows too low: they
  belong to A03 to A12. With this the picture is sharp over the whole field and the magnification is
  the same everywhere; as printed there is no picture.
- The table prints a half angle of view of 72.1 degrees and no size of the display. A ray that
  leaves the display parallel to the axis at a height of 8.5 mm goes to the screen at this angle, so
  this height is used as the edge of the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
