# Projection system with a curved mirror, 15 lenses, f/1.89

- lens: US11579424B2/example-1
- source: US11579424B2
- example: Example 1, in text.md
- type: projection lens
- elements: 17
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- f_number: 1.89
- numerical_aperture: 0.264
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a screen very close to the projector, by Seiko Epson, from the patent
"Projection system and projector". 15 lenses make a real image of the display inside. A curved
mirror behind them enlarges it on the screen, about 161 times. 7 surfaces are aspheric. All faces
share one axis; only one half of the field is used.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 8.5 from surface 1.
- Stop: surface 15.
- Numerical aperture at the object 0.264.
- Fields, object height in mm as (x, y): (0, 3.9), (0, 7.8), (0, 11.7).
- Image: the screen, at the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 35.95 | 1.51633 / 64.14 | plane plate |
| 2 | sphere | infinity | 5 | air |  |
| 3 | sphere | 87.70723 | 6.286115 | 1.804198 / 46.5 |  |
| 4 | sphere | -57.08763 | 0.1 | air |  |
| 5 | sphere | 50.11481 | 8.933336 | 1.70122 / 51.06 |  |
| 6 | sphere | -31.33958 | 1 | 2.0297 / 22.486 |  |
| 7 | sphere | -743.77014 | 0.1 | air |  |
| 8 | sphere | 33.3983 | 10 | 1.609833 / 57.68 |  |
| 9 | sphere | -36.95306 | 1 | 2.0508 / 26.942 |  |
| 10 | sphere | 22.94065 | 0.712798 | air |  |
| 11 | sphere | 26.07013 | 3.050884 | 1.907998 / 17.47 |  |
| 12 | sphere | 68.49901 | 0.2 | air |  |
| 13 | sphere | 26.30055 | 7.536026 | 1.531802 / 37.64 |  |
| 14 | sphere | -33.7375 | 5.5 | air |  |
| 15 | sphere | infinity | 5.1014 | air | stop |
| 16 | sphere | 139.13247 | 2 | 2.0508 / 26.942 |  |
| 17 | sphere | 22.61295 | 1.279802 | air |  |
| 18 | sphere | 38.82127 | 5.472202 | 1.827946 / 18.85 |  |
| 19 | sphere | -10.25786 | 2 | 2.0508 / 26.942 |  |
| 20 | sphere | -103.80704 | 15.256816 | air |  |
| 21 | sphere | 67.45796 | 15.249276 | 1.721004 / 21.74 |  |
| 22 | sphere | -21 | 2 | 1.986125 / 16.48 |  |
| 23 | sphere | -85.63363 | 1 | air |  |
| 24 | even asphere | 89.39521 | 6 | 1.531131 / 55.75 |  |
| 25 | even asphere | 135.83386 | 10.821826 | air |  |
| 26 | even asphere | -40.60878 | 6 | 1.531131 / 55.75 |  |
| 27 | even asphere | 75.15821 | 3.949519 | air |  |
| 28 | even asphere | 75 | 40 | 1.509398 / 56.47 |  |
| 29 | even asphere | -20.69003 | -40 | mirror |  |
| 30 | even asphere | 75 | -340 | air |  |
| 31 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 24 | 5.77429 | -1.277984E-05 | 4.854237E-08 | -4.719966E-11 | 0 |
| 25 | 15.54549 | -1.429342E-05 | 5.874813E-08 | -6.402841E-11 | 0 |
| 26 | -18.53268 | 1.768906E-05 | -2.148942E-08 | 1.683947E-12 | 0 |
| 27 | 6.360499 | -2.834254E-05 | 1.085867E-08 | -7.956799E-12 | 0 |
| 28 | 2.73436 | 1.999342E-06 | 5.655581E-10 | -1.110814E-12 | 5.978994E-16 |
| 29 | -3.946039 | -2.068501E-05 | 6.298578E-08 | -1.022231E-10 | 8.568319E-14 |
| 30 | 2.73436 | 1.999342E-06 | 5.655581E-10 | -1.110814E-12 | 5.978994E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_height | height on the screen | ray from the edge of the display | 1896.639 | mm | 10 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is listed from the display to the screen, as in the patent.
- The focal length is not printed. The table gives -2.241 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
