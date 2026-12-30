# Projection system with a curved mirror, 10 lenses, f/2

- lens: US10802389B2/example-2
- source: US10802389B2
- example: Example 2, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 2.82
- f_number: 2
- half_field_deg: 72
- numerical_aperture: 0.25
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a screen very close to the projector, by Seiko Epson, from the patent
"Projection system and projection-type image display apparatus". 10 lenses make a real image of the
display inside. A curved mirror behind them enlarges it on the screen, about 101 to 171 times. 5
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
- Stop: surface 13.
- Numerical aperture at the object 0.25.
- Fields, object height in mm as (x, y): (0, 2.8), (0, 5.7), (0, 8.5).
- Image: the screen, at the last thickness.

| position | d15 | d17 | d19 | d22 |
|---|---|---|---|---|
| 1 | 19.736 | 2.232 | 28 | -376.756 |
| 2 | 19.318 | 2.225 | 28.33 | -305.269 |
| 3 | 20.171 | 2.239 | 27.659 | -504.219 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 22.92 | 1.51633 / 64.1 | plane plate |
| 2 | sphere | infinity | 1 | air |  |
| 3 | sphere | 233.602 | 4.633 | 1.92286 / 20.9 |  |
| 4 | sphere | -31.948 | 0.15 | air |  |
| 5 | sphere | 15.973 | 6 | 1.62041 / 60.3 |  |
| 6 | sphere | -217.943 | 1 | 1.92286 / 20.9 |  |
| 7 | sphere | 17.252 | 4 | 1.51633 / 64.1 |  |
| 8 | sphere | 251.993 | 0.103 | air |  |
| 9 | sphere | 16.864 | 5 | 1.48749 / 70.2 |  |
| 10 | sphere | -21.447 | 1 | 2.001 / 29.1 |  |
| 11 | sphere | 7.789 | 3.5 | 1.74077 / 27.8 |  |
| 12 | sphere | 253.389 | 2.095 | air |  |
| 13 | sphere | infinity | 4 | air | stop |
| 14 | sphere | -9.917 | 2 | 1.92286 / 20.9 |  |
| 15 | sphere | -9.449 | d15 | air |  |
| 16 | even asphere | 16.998 | 4.771 | 1.53116 / 56.0 |  |
| 17 | even asphere | -161.456 | d17 | air |  |
| 18 | even asphere | 259.556 | 1.8 | 1.53116 / 56.0 |  |
| 19 | even asphere | 14.605 | d19 | air |  |
| 20 | sphere | infinity | 55 | air |  |
| 21 | sphere | infinity | 45 | air |  |
| 22 | even asphere | -34.621 | d22 | mirror |  |
| 23 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 16 | 0 | -8.0074E-05 | 4.0677E-07 | -2.1234E-09 | 5.5293E-13 | 0 | 0 |
| 17 | 0 | 1.2524E-04 | 1.2998E-07 | -3.1647E-09 | 5.1021E-12 | 0 | 0 |
| 18 | -89 | 1.3771E-04 | -6.5372E-07 | 1.8678E-09 | -3.3643E-12 | 0 | 0 |
| 19 | -0.48675 | -1.3436E-04 | 2.7904E-07 | -4.3024E-10 | -6.5976E-13 | 0 | 0 |
| 22 | -0.83296 | 3.225E-06 | -2.44E-09 | 1.9808E-12 | -1.0792E-15 | 3.2787E-19 | -4.1519E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 2.82 | mm | 0.0113 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is listed from the display to the screen, as in the patent.
- Two flat mirrors fold the light between the lenses and the curved mirror. They are left out here:
  the path is drawn straight, with the same distances, and the signs behind each mirror are turned.
- The table prints a half angle of view of 72 degrees and no size of the display. A ray that leaves
  the display parallel to the axis at a height of 8.5 mm goes to the screen at this angle, so this
  height is used as the edge of the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
