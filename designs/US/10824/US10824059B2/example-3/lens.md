# Projection system with a curved mirror, 9 lenses, f/2

- lens: US10824059B2/example-3
- source: US10824059B2
- example: Example 3, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 2.81
- f_number: 2
- half_field_deg: 72.1
- numerical_aperture: 0.25
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a screen very close to the projector, by Seiko Epson, from the patent
"Projection system and projection-type image display apparatus". 9 lenses make a real image of the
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
- Stop: surface 12.
- Numerical aperture at the object 0.25.
- Fields, object height in mm as (x, y): (0, 2.8), (0, 5.7), (0, 8.5).
- Image: the screen, at the last thickness.

| position | d15 | d17 | d19 | d20 |
|---|---|---|---|---|
| 1 | 8.604 | 5.086 | 69.827 | -376.756 |
| 2 | 8.4 | 5.134 | 69.983 | -306.717 |
| 3 | 8.797 | 5.036 | 69.684 | -501.359 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 22.92 | 1.51633 / 64.1 | plane plate |
| 2 | sphere | infinity | 1 | air |  |
| 3 | even asphere | 35 | 4.967 | 1.72903 / 54.0 |  |
| 4 | even asphere | -48.571 | 0.15 | air |  |
| 5 | sphere | 19.653 | 4.5 | 1.497 / 81.5 |  |
| 6 | sphere | -245.467 | 0.1 | air |  |
| 7 | sphere | 158.455 | 1.686 | 2.00069 / 25.5 |  |
| 8 | sphere | 34.653 | 0.1 | air |  |
| 9 | sphere | 15.357 | 5 | 1.57099 / 50.8 |  |
| 10 | sphere | -13.107 | 1.2 | 2.001 / 29.1 |  |
| 11 | sphere | 969.127 | 6.299 | air |  |
| 12 | sphere | infinity | 3 | air | stop |
| 13 | sphere | 605.915 | 1 | 2.001 / 29.1 |  |
| 14 | sphere | 12.975 | 3 | 1.84666 / 23.8 |  |
| 15 | sphere | -36.8 | d15 | air |  |
| 16 | even asphere | 15.167 | 3.5 | 1.53116 / 56.0 |  |
| 17 | even asphere | 27.732 | d17 | air |  |
| 18 | even asphere | -11.886 | 2 | 1.53116 / 56.0 |  |
| 19 | even asphere | 207.359 | d19 | air |  |
| 20 | even asphere | -31.891 | d20 | mirror |  |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 7.2822E-05 | 7.0327E-08 | -8.5854E-10 | 4.5881E-12 | 0 | 0 |
| 4 | 0 | 5.6369E-05 | 1.66E-07 | -1.6173E-09 | 4.7174E-12 | 0 | 0 |
| 16 | 0 | -1.6403E-04 | 1.1653E-06 | -1.2931E-08 | 0 | 0 | 0 |
| 17 | 0 | -2.0601E-04 | 2.1175E-06 | -9.7774E-09 | 0 | 0 | 0 |
| 18 | -0.36623 | 6.049E-05 | 7.849E-07 | 4.1586E-09 | 2.5469E-11 | -3.8495E-13 | 0 |
| 19 | 0 | 6.0573E-06 | -2.7606E-07 | 1.4009E-09 | -3.8783E-12 | -1.1434E-14 | 0 |
| 20 | -0.76477 | 2.6087E-06 | -2.1636E-09 | 1.7707E-12 | -9.2004E-16 | 2.3075E-19 | -2.2054E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 2.81 | mm | 0.0112 | printed | Table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is listed from the display to the screen, as in the patent.
- The table prints a half angle of view of 72.1 degrees and no size of the display. A ray that
  leaves the display parallel to the axis at a height of 8.5 mm goes to the screen at this angle, so
  this height is used as the edge of the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
