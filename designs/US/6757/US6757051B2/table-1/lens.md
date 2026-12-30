# Lithography lens with two mirrors, 157 nm, NA 0.75, table 1

- lens: US6757051B2/table-1
- source: US6757051B2
- example: Table 1, in text.md
- type: lithography, mirrors and lenses
- elements: 11
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.75
- wavelength_um: 0.1576
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 157 nm, by Nikon, from the patent
"Projection optical system, manufacturing method thereof, and projection exposure apparatus". Two
mirrors with a hole in the middle fold the light on one straight axis. The light passes some
surfaces near the mirrors more than once, and the table lists each pass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 157.6 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 201.4588 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.1875.
- Field: image heights up to 8.2.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 199.4802 | 23.6189 | 1.56 |  |
| 2 | sphere | 1933.2675 | 269.2901 | air |  |
| 3 | even asphere | 248.9463 | 38.4449 | 1.56 |  |
| 4 | sphere | 1002.9474 | 19.112 | air |  |
| 5 | sphere | 109.3351 | 28.6306 | 1.56 |  |
| 6 | even asphere | 143.401 | 21 | air |  |
| 7 | sphere | infinity | 35.4787 | air | stop |
| 8 | even asphere | -1979.6492 | 27.8589 | 1.56 |  |
| 9 | sphere | 215.9777 | 13.6424 | air |  |
| 10 | even asphere | 838.3987 | 20.3225 | 1.56 |  |
| 11 | sphere | -252.7298 | 143.5573 | air |  |
| 12 | sphere | -475.0282 | 25.5347 | 1.56 |  |
| 13 | even asphere | -98.4914 | 12.588 | air |  |
| 14 | sphere | 174.9476 | 50 | 1.56 |  |
| 15 | even asphere | 249.0939 | 370.28 | air |  |
| 16 | even asphere | -965.4467 | 42.8265 | 1.56 |  |
| 17 | sphere | -8820.5445 | -42.8265 | mirror | mirror |
| 18 | even asphere | -965.4467 | -223.7172 | air |  |
| 19 | sphere | 346.8643 | 223.7172 | mirror | mirror |
| 20 | even asphere | -965.4467 | 42.8265 | 1.56 |  |
| 21 | sphere | -8820.5445 | 10 | air |  |
| 22 | sphere | infinity |  |  | image |

The number in the material column is the index at 157.6 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -9.61173E-09 | -2.14569E-13 | 7.5916E-18 | -5.90665E-22 | 0 | 0 |
| 3 | 0 | -1.55615E-07 | -4.68023E-12 | 3.66473E-18 | 2.76851E-21 | 4.46701E-25 | 0 |
| 6 | 0 | -1.49247E-07 | 2.48237E-12 | 1.10343E-15 | -6.65598E-20 | -2.15738E-24 | 0 |
| 8 | 0 | -9.40388E-08 | -4.01544E-12 | -6.89483E-17 | 1.70469E-20 | -6.15241E-24 | 0 |
| 10 | 0 | 1.88036E-08 | -1.59516E-12 | -3.15148E-16 | -2.20945E-20 | 0 | 0 |
| 13 | 0 | 1.67077E-07 | -2.42295E-12 | 1.58927E-15 | -1.11815E-19 | 1.37831E-23 | 0 |
| 15 | 0 | -1.42562E-07 | 2.11E-11 | -3.82147E-15 | 2.44894E-19 | 0 | 0 |
| 16 | 17.06579 | 7.654E-09 | -7.96595E-15 | -8.9574E-19 | 6.26276E-23 | -1.26805E-27 | 1.50073E-32 |
| 18 | 17.06579 | 7.654E-09 | -7.96595E-15 | -8.9574E-19 | 6.26276E-23 | -1.26805E-27 | 1.50073E-32 |
| 20 | 17.06579 | 7.654E-09 | -7.96595E-15 | -8.9574E-19 | 6.26276E-23 | -1.26805E-27 | 1.50073E-32 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.75. The one at the object is
  calculated with the magnification.
- Misprint: D (A10) of the aspheric surface ASP8 (surfaces 16, 18 and 20) is printed as 6.26276e-28.
  6.26276e-23 is used. Only so do the rays meet in one point.
- Misprint: B (A6) of the aspheric surface ASP1 (surface 1) is printed as -2.14569e-18. -2.14569e-13
  is used. It has the size of the other terms then, and the path difference falls further.
- Field: the image circle has a diameter of 16.4 mm.
- With this correction the path difference on the axis at NA 0.75 is 0.014 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
