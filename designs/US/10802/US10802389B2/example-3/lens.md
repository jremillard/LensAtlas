# Projection system with a curved mirror, 9 lenses, f/2.02

- lens: US10802389B2/example-3
- source: US10802389B2
- example: Example 3, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 3.71
- f_number: 2.02
- half_field_deg: 72.3
- numerical_aperture: 0.2475
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a screen very close to the projector, by Seiko Epson, from the patent
"Projection system and projection-type image display apparatus". 9 lenses make a real image of the
display inside. A curved mirror behind them enlarges it on the screen, about 102 to 171 times. 5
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

- Object at a distance of 6.01 from surface 1.
- Stop: surface 13.
- Numerical aperture at the object 0.2475.
- Fields, object height in mm as (x, y): (0, 3.8), (0, 7.6), (0, 11.3).
- Image: the screen, at the last thickness.

| position | d15 | d17 | d19 | d22 |
|---|---|---|---|---|
| 1 | 36.943 | 13.827 | 38 | -501 |
| 2 | 36.268 | 14.034 | 38.469 | -409.664 |
| 3 | 37.671 | 13.621 | 37.478 | -663.764 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 26.82 | 1.51633 / 64.1 | plane plate |
| 2 | sphere | infinity | 1 | air |  |
| 3 | sphere | 4427.571 | 5.554 | 1.90366 / 31.3 |  |
| 4 | sphere | -35.191 | 3.14 | air |  |
| 5 | sphere | 36.643 | 9.351 | 1.497 / 81.5 |  |
| 6 | sphere | -21.214 | 1.2 | 1.90366 / 31.3 |  |
| 7 | sphere | 26.325 | 0.1 | air |  |
| 8 | sphere | 18.47 | 7 | 1.48749 / 70.2 |  |
| 9 | sphere | -43.236 | 2.383 | air |  |
| 10 | sphere | 21.997 | 8.5 | 1.72825 / 28.5 |  |
| 11 | sphere | -14 | 1.1 | 1.90366 / 31.3 |  |
| 12 | sphere | 20.667 | 8.072 | air |  |
| 13 | sphere | infinity | 7 | air | stop |
| 14 | sphere | -427.198 | 5 | 1.6228 / 57.1 |  |
| 15 | sphere | -22.902 | d15 | air |  |
| 16 | even asphere | 50 | 4 | 1.53116 / 56.0 |  |
| 17 | even asphere | 315.178 | d17 | air |  |
| 18 | even asphere | -22.379 | 3 | 1.53116 / 56.0 |  |
| 19 | even asphere | -135.485 | d19 | air |  |
| 20 | sphere | infinity | 83 | air |  |
| 21 | sphere | infinity | 69 | air |  |
| 22 | even asphere | -53.792 | d22 | mirror |  |
| 23 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 16 | 0 | -5.9708E-05 | -1.6195E-08 | 1.8765E-10 | 0 | 0 |
| 17 | 0 | -6.0203E-05 | 8.553E-08 | 3.1464E-11 | 0 | 0 |
| 18 | -2.85691 | 4.2131E-05 | -5.5173E-08 | 2.0957E-11 | -2.8394E-14 | 0 |
| 19 | 0 | 4.1817E-05 | -1.4187E-07 | 2.502E-10 | -2.8674E-13 | 1.3545E-16 |
| 22 | -3.48045 | -1.1907E-06 | 3.2218E-10 | -6.5789E-14 | 7.5755E-18 | -3.7027E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 3.71 | mm | 0.0148 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is listed from the display to the screen, as in the patent.
- Two flat mirrors fold the light between the lenses and the curved mirror. They are left out here:
  the path is drawn straight, with the same distances, and the signs behind each mirror are turned.
- The table prints a half angle of view of 72.3 degrees and no size of the display. A ray that
  leaves the display parallel to the axis at a height of 11.3 mm goes to the screen at this angle,
  so this height is used as the edge of the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
