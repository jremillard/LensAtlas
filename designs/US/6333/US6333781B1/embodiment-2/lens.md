# Lithography lens for 248 nm, NA 0.65, 1/5, embodiment 2

- lens: US6333781B1/embodiment-2
- source: US6333781B1
- example: Table 2a, in text.md
- type: lithography, lenses
- elements: 30
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.65
- wavelength_um: 0.248
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with ultraviolet light of 248 nm, by Nikon, from
the patent "Projection optical system and exposure apparatus and method".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248 nm, the wavelength of the lens.

## System

- Object at a distance of 86.551 from surface 1.
- Stop: surface 46.
- Numerical aperture at the object 0.13.
- Field: image heights up to 15.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2589.405 | 20 | 1.50839 |  |
| 2 | -570.803 | 4.586 | air |  |
| 3 | -448.305 | 17.5 | 1.50839 |  |
| 4 | 327.304 | 6.322 | air |  |
| 5 | 484.159 | 34.264 | 1.50839 |  |
| 6 | -337.77 | 1 | air |  |
| 7 | 222.215 | 34.773 | 1.50839 |  |
| 8 | -2310.615 | 1 | air |  |
| 9 | 256.513 | 23.402 | 1.50839 |  |
| 10 | 1038.413 | 1 | air |  |
| 11 | 246.864 | 21.364 | 1.50839 |  |
| 12 | 108.069 | 25.409 | air |  |
| 13 | 536.405 | 24.189 | 1.50839 |  |
| 14 | -326.65 | 1 | air |  |
| 15 | infinity | 14 | 1.50839 |  |
| 16 | 132.563 | 25.824 | air |  |
| 17 | -192.521 | 14 | 1.50839 |  |
| 18 | 244.83 | 23.592 | air |  |
| 19 | -137.386 | 14 | 1.50839 |  |
| 20 | infinity | 25.658 | air |  |
| 21 | infinity | 37.025 | 1.50839 |  |
| 22 | -173.321 | 12.535 | air |  |
| 23 | -129.655 | 35.186 | 1.50839 |  |
| 24 | -191.719 | 1 | air |  |
| 25 | -717.342 | 25.908 | 1.50839 |  |
| 26 | -279.181 | 1 | air |  |
| 27 | 6187.075 | 25.692 | 1.50839 |  |
| 28 | -466.07 | 1 | air |  |
| 29 | 582.666 | 24.582 | 1.50839 |  |
| 30 | -1567.926 | 1 | air |  |
| 31 | 211.511 | 32.42 | 1.50839 |  |
| 32 | 727.206 | 1 | air |  |
| 33 | 205.926 | 34.5 | 1.50839 |  |
| 34 | 138.35 | 10.782 | air |  |
| 35 | 188.301 | 20.142 | 1.50839 |  |
| 36 | 132.729 | 36.26 | air |  |
| 37 | -225.973 | 15 | 1.50839 |  |
| 38 | 258.427 | 33.289 | air |  |
| 39 | -147.108 | 21.204 | 1.50839 |  |
| 40 | -2917.948 | 11.975 | air |  |
| 41 | -357.473 | 25.236 | 1.50839 |  |
| 42 | -223.201 | 7.038 | air |  |
| 43 | infinity | 8.26 | air |  |
| 44 | 2119.485 | 37.246 | 1.50839 |  |
| 45 | -251.127 | 0 | air |  |
| 46 | infinity | 9.042 | air | stop |
| 47 | 473.778 | 35.983 | 1.50839 |  |
| 48 | -712.648 | 22.514 | air |  |
| 49 | -248.337 | 29.919 | 1.50839 |  |
| 50 | -308.957 | 1 | air |  |
| 51 | 954.824 | 30.124 | 1.50839 |  |
| 52 | -777.965 | 1 | air |  |
| 53 | 269.898 | 32.812 | 1.50839 |  |
| 54 | 971.838 | 1 | air |  |
| 55 | 184.725 | 34.605 | 1.50839 |  |
| 56 | 422.567 | 1 | air |  |
| 57 | 140.115 | 38.657 | 1.50839 |  |
| 58 | 385.984 | 5.754 | air |  |
| 59 | 667.269 | 26.967 | 1.50839 |  |
| 60 | 81.075 | 26.49 | air |  |
| 61 | 84.983 | 56.917 | 1.50839 |  |
| 62 | 526.743 | 17.504 | air |  |

The number in the material column is the index at 248 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.2 |  | 0.0008 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.65. The one at the object is
  calculated with the magnification.
- Misprint: surface 15 is printed as without a radius. A plane surface is used. The magnification
  follows only so.
- Field: the image field has a diameter of 31.2 mm.
- With this correction the path difference on the axis at NA 0.65 is 0.034 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
