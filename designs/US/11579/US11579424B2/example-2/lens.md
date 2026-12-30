# Projection system with a curved mirror, 15 lenses, f/1.95

- lens: US11579424B2/example-2
- source: US11579424B2
- example: Example 2, in text.md
- type: projection lens
- elements: 17
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- f_number: 1.95
- numerical_aperture: 0.257
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a screen very close to the projector, by Seiko Epson, from the patent
"Projection system and projector". 15 lenses make a real image of the display inside. A curved
mirror behind them enlarges it on the screen, about 162 times. 7 surfaces are aspheric. All faces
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
- Numerical aperture at the object 0.257.
- Fields, object height in mm as (x, y): (0, 3.9), (0, 7.8), (0, 11.7).
- Image: the screen, at the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 35.95 | 1.51633 / 64.14 | plane plate |
| 2 | sphere | infinity | 5 | air |  |
| 3 | sphere | 84.24049 | 6.182427 | 1.78433 / 47.23 |  |
| 4 | sphere | -60.46428 | 0.1 | air |  |
| 5 | sphere | 52.68233 | 8.542616 | 1.687086 / 51.88 |  |
| 6 | sphere | -31.50464 | 1 | 2.0508 / 26.942 |  |
| 7 | sphere | -539.06938 | 0.1 | air |  |
| 8 | sphere | 37.63411 | 10.764813 | 1.618081 / 56.93 |  |
| 9 | sphere | -34.60962 | 3.83691 | 2.0508 / 26.942 |  |
| 10 | sphere | 22.29565 | 0.668661 | air |  |
| 11 | sphere | 25.43621 | 3.010487 | 1.930449 / 17.16 |  |
| 12 | sphere | 73.69967 | 0.2 | air |  |
| 13 | sphere | 25.84789 | 7.294718 | 1.547555 / 65.04 |  |
| 14 | sphere | -33.05775 | 5.5 | air |  |
| 15 | sphere | infinity | 5.1 | air | stop |
| 16 | sphere | 146.36652 | 2 | 2.0508 / 26.942 |  |
| 17 | sphere | 28.57796 | 1.306849 | air |  |
| 18 | sphere | 58.63527 | 4.994942 | 1.830024 / 18.81 |  |
| 19 | sphere | -10.53022 | 2 | 2.0508 / 26.942 |  |
| 20 | sphere | -84.82778 | 17.2598 | air |  |
| 21 | sphere | 53.50377 | 20 | 1.73334 / 21.32 |  |
| 22 | sphere | -21.07109 | 3.569619 | 1.991895 / 17.11 |  |
| 23 | sphere | -158.04724 | 5.807116 | air |  |
| 24 | even asphere | 148.47075 | 6 | 1.531131 / 55.75 |  |
| 25 | even asphere | 650.63668 | 9.065182 | air |  |
| 26 | even asphere | -40.83487 | 6 | 1.531131 / 55.75 |  |
| 27 | even asphere | 75.54135 | 3.815481 | air |  |
| 28 | even asphere | 75 | 40 | 1.509398 / 56.47 |  |
| 29 | even asphere | -20.55626 | -40 | mirror |  |
| 30 | even asphere | 75 | -340 | air |  |
| 31 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 24 | 5.515539 | -1.299777E-05 | 4.968559E-08 | -4.431729E-11 | 0 |
| 25 | 100 | -1.40102E-05 | 5.906768E-08 | -6.10124E-11 | 0 |
| 26 | -17.60956 | 1.78046E-05 | -2.075195E-08 | 1.118352E-12 | 0 |
| 27 | 6.356227 | -2.776687E-05 | 1.076245E-08 | -7.204845E-12 | 0 |
| 28 | 2.661693 | 1.778649E-06 | 7.496096E-10 | -1.182048E-12 | 5.865021E-16 |
| 29 | -4.071838 | -2.121738E-05 | 6.316358E-08 | -1.009726E-10 | 8.489819E-14 |
| 30 | 2.661693 | 1.778649E-06 | 7.496096E-10 | -1.182048E-12 | 5.865021E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_height | height on the screen | ray from the edge of the display | 1920.039 | mm | 25 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is listed from the display to the screen, as in the patent.
- The aspheric table for surfaces 29 and 30 is printed one row too low: the line of the conic
  constant has the radius, the line of the fourth order has the conic constant, and so on. It is
  read one row higher; surface 30 then has the same terms as surface 28 (the same face), and the
  picture is sharp.
- The table prints "Reflection" for surfaces 12 to 20. They are lens faces that light goes through,
  as in example 1; the picture is sharp this way.
- The focal length is not printed. The table gives -2.236 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
