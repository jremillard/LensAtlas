# Projection system with a curved mirror, 10 lenses, f/2.44

- lens: US10802389B2/example-1
- source: US10802389B2
- example: Example 1, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 2.88
- f_number: 2.44
- half_field_deg: 71.8
- numerical_aperture: 0.2049
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a screen very close to the projector, by Seiko Epson, from the patent
"Projection system and projection-type image display apparatus". 10 lenses make a real image of the
display inside. A curved mirror behind them enlarges it on the screen, about 101 to 171 times. 7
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
- Stop: surface 14.
- Numerical aperture at the object 0.2049.
- Fields, object height in mm as (x, y): (0, 2.8), (0, 5.7), (0, 8.5).
- Image: the screen, at the last thickness.

| position | d16 | d18 | d20 | d23 |
|---|---|---|---|---|
| 1 | 14.008 | 2.343 | 21.139 | -376.756 |
| 2 | 13.739 | 2.373 | 21.31 | -305.444 |
| 3 | 14.204 | 2.32 | 21.898 | -504.33 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 22.92 | 1.51633 / 64.1 | plane plate |
| 2 | sphere | infinity | 1 | air |  |
| 3 | sphere | 29.122 | 5.929 | 1.92286 / 20.9 |  |
| 4 | sphere | -53.481 | 0.15 | air |  |
| 5 | sphere | 30.494 | 7 | 1.497 / 81.5 |  |
| 6 | sphere | -14.959 | 1 | 1.92286 / 20.9 |  |
| 7 | sphere | 22.255 | 0.15 | air |  |
| 8 | even asphere | 12.5 | 4.491 | 1.497 / 81.5 |  |
| 9 | even asphere | 89.379 | 0.135 | air |  |
| 10 | sphere | 13.933 | 5.5 | 1.48749 / 70.2 |  |
| 11 | sphere | -11.01 | 1 | 1.90043 / 37.4 |  |
| 12 | sphere | 7.14 | 4.5 | 1.76182 / 26.5 |  |
| 13 | sphere | -67.809 | 2.313 | air |  |
| 14 | sphere | infinity | 4 | air | stop |
| 15 | sphere | -18.813 | 2 | 1.8 / 29.8 |  |
| 16 | sphere | -13.423 | d16 | air |  |
| 17 | even asphere | 15.914 | 3.5 | 1.53116 / 56.0 |  |
| 18 | even asphere | -93.779 | d18 | air |  |
| 19 | even asphere | -34.888 | 2 | 1.53116 / 56.0 |  |
| 20 | even asphere | 18.542 | d20 | air |  |
| 21 | sphere | infinity | 48 | air |  |
| 22 | sphere | infinity | 37 | air |  |
| 23 | even asphere | -28.425 | d23 | mirror |  |
| 24 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 8 | 0 | 3.4798E-05 | -7.1435E-08 | 5.5192E-09 | 0 | 0 | 0 |
| 9 | 0 | 1.0184E-05 | -7.7442E-07 | -2.4043E-09 | 0 | 0 | 0 |
| 17 | 0 | -1.5438E-04 | 5.8105E-07 | -3.957E-09 | 0 | 0 | 0 |
| 18 | 0 | 2.0444E-06 | 1.6057E-06 | -8.862E-09 | 0 | 0 | 0 |
| 19 | 6.23015 | 1.4603E-04 | 4.2397E-07 | -3.1498E-09 | 0 | 0 | 0 |
| 20 | 0 | -1.4966E-04 | 2.6829E-07 | -2.7439E-10 | -5.0735E-12 | 0 | 0 |
| 23 | -0.57313 | 6.3727E-06 | -3.0433E-09 | 2.7284E-12 | -1.0655E-15 | 1.7204E-19 | 8.5761E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 2.88 | mm | 0.0115 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is listed from the display to the screen, as in the patent.
- Two flat mirrors fold the light between the lenses and the curved mirror. They are left out here:
  the path is drawn straight, with the same distances, and the signs behind each mirror are turned.
- The table prints a half angle of view of 71.8 degrees and no size of the display. A ray that
  leaves the display parallel to the axis at a height of 8.5 mm goes to the screen at this angle, so
  this height is used as the edge of the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
