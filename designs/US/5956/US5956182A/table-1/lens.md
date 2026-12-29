# Lithography lens for 248 nm, NA 0.6, embodiment 1

- lens: US5956182A/table-1
- source: US5956182A
- example: Table 1, in text.md
- type: lithography, lenses
- elements: 30
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- wavelength_um: 0.248
- reading: AI

## Description

A reduction lens for wafer steppers with ultraviolet light of 248 nm, by Nikon, from the patent
"Projection optical system". 29 lenses of quartz and a filter.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248 nm, the wavelength of the lens.

## System

- Object at a distance of 105.268 from surface 1.
- Stop: surface 47.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -669.68334 | 20 | 1.50839 |  |
| 2 | -309.99459 | 0.1 | air |  |
| 3 | 210.29663 | 27.886 | 1.50839 |  |
| 4 | -516.37585 | 0.1 | air |  |
| 5 | 270.30754 | 19.249 | 1.50839 |  |
| 6 | -7567.33941 | 0.1 | air |  |
| 7 | 182.90544 | 11 | 1.50839 |  |
| 8 | 104.85643 | 20.5 | air |  |
| 9 | -264.44547 | 11 | 1.50839 |  |
| 10 | 172.70392 | 16 | air |  |
| 11 | -249.30625 | 11 | 1.50839 |  |
| 12 | 235.21985 | 35.766 | air |  |
| 13 | -111.29536 | 23.005 | 1.50839 |  |
| 14 | -133.3239 | 0.1 | air |  |
| 15 | -460.00737 | 30 | 1.50839 |  |
| 16 | -223.26007 | 0.1 | air |  |
| 17 | 1915.62813 | 30 | 1.50839 |  |
| 18 | -211.7531 | 0.1 | air |  |
| 19 | 161.95905 | 40 | 1.50839 |  |
| 20 | -3974.64491 | 22.406 | air |  |
| 21 | -745.39682 | 10 | 1.50839 |  |
| 22 | -9743.67518 | 26.532 | air |  |
| 23 | 268.27626 | 11 | 1.50839 |  |
| 24 | 114.96474 | 27 | air |  |
| 25 | -228.25526 | 11 | 1.50839 |  |
| 26 | 167.51021 | 34 | air |  |
| 27 | -130 | 11 | 1.50839 |  |
| 28 | -1300.88357 | 7.742 | air |  |
| 29 | -311.67129 | 25 | 1.50839 |  |
| 30 | -190.88633 | 0.1 | air |  |
| 31 | 2674.55282 | 37 | 1.50839 |  |
| 32 | -228.59122 | 0.1 | air |  |
| 33 | 1317.72265 | 35 | 1.50839 |  |
| 34 | -317.6071 | 0.1 | air |  |
| 35 | 193.21354 | 50 | 1.50839 |  |
| 36 | -1045.7382 | 0.1 | air |  |
| 37 | 165.16413 | 24 | 1.50839 |  |
| 38 | 308.29209 | 7.565 | air |  |
| 39 | 856.28379 | 11 | 1.50839 |  |
| 40 | 130.379 | 35 | air |  |
| 41 | -249.45861 | 11 | 1.50839 |  |
| 42 | 175.52447 | 32 | air |  |
| 43 | -144.77608 | 11 | 1.50839 |  |
| 44 | -740.78121 | 3.986 | air |  |
| 45 | infinity | 5 | 1.50839 |  |
| 46 | infinity | 3.986 | air |  |
| 47 | infinity | 5.986 | air | stop |
| 48 | -613.66107 | 25.598 | 1.50839 |  |
| 49 | -187.6513 | 0.1 | air |  |
| 50 | 602.78505 | 35 | 1.50839 |  |
| 51 | -295.5474 | 0.1 | air |  |
| 52 | 213.08484 | 35 | 1.50839 |  |
| 53 | -2955.27523 | 0.1 | air |  |
| 54 | 173.99718 | 33.578 | 1.50839 |  |
| 55 | 1169.89682 | 0.1 | air |  |
| 56 | 151.76291 | 32.183 | 1.50839 |  |
| 57 | 296.12642 | 10.384 | air |  |
| 58 | -963.67753 | 26.4 | 1.50839 |  |
| 59 | 1673.62416 | 1.909 | air |  |
| 60 | 787.0441 | 63.396 | 1.50839 |  |
| 61 | -773.033 | 20.467 | air |  |

The number in the material column is the index at 248 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.6. The one at the object is
  calculated with the magnification.
- Field: 13.2 mm is the largest image height of the aberration plots.
- With NA 0.6 the path difference on the axis is 0.015 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
