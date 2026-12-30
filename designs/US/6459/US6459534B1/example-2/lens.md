# Lithography lens for 193 nm, NA 0.65, example 2

- lens: US6459534B1/example-2
- source: US6459534B1
- example: Numerical example 2, in text.md
- type: lithography, lenses
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.65
- wavelength_um: 0.1934
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 193 nm, by Canon, from the patent
"Projection optical system and projection exposure apparatus with the same, and device manufacturing
method". All lenses are quartz glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 193.4 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 78.337 from surface 1.
- Stop: surface 23.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 13.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 11 | 1.56020 |  |
| 2 | 291.96 | 13.576 | air | asphere |
| 3 | -2468.391 | 18.43 | 1.56020 |  |
| 4 | -212.937 | 2.174 | air |  |
| 5 | 632.275 | 36.661 | 1.56020 |  |
| 6 | -195.51 | 1.716 | air |  |
| 7 | 209.897 | 30.803 | 1.56020 | asphere |
| 8 | infinity | 10.964 | air |  |
| 9 | 179.37 | 11.379 | 1.56020 |  |
| 10 | 85.411 | 36.359 | air |  |
| 11 | infinity | 9.31 | 1.56020 |  |
| 12 | 137.526 | 70.188 | air | asphere |
| 13 | -94.815 | 9.31 | 1.56020 |  |
| 14 | 354.874 | 22.479 | air |  |
| 15 | -94.483 | 10.344 | 1.56020 |  |
| 16 | -819.857 | 20.429 | air |  |
| 17 | -1867.588 | 33.299 | 1.56020 |  |
| 18 | -217.001 | 1 | air |  |
| 19 | infinity | 40 | 1.56020 |  |
| 20 | -234.059 | 1 | air | asphere |
| 21 | 477.242 | 37.938 | 1.56020 |  |
| 22 | -515.192 | 86.709 | air |  |
| 23 | infinity | 120.402 | air | stop |
| 24 | 298.27 | 48.2 | 1.56020 | asphere |
| 25 | infinity | 11.574 | air |  |
| 26 | 275.687 | 36.978 | 1.56020 | asphere |
| 27 | infinity | 10.799 | air |  |
| 28 | 203.097 | 32.137 | 1.56020 |  |
| 29 | 533.727 | 2.293 | air |  |
| 30 | 186.253 | 28.417 | 1.56020 |  |
| 31 | 1013.907 | 5.512 | air |  |
| 32 | 1325.581 | 18.749 | 1.56020 |  |
| 33 | 107.474 | 22.379 | air |  |
| 34 | 180.126 | 18.257 | 1.56020 | asphere |
| 35 | infinity | 50.898 | air |  |

The number in the material column is the index at 193.4 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 3.73623E-08 | 1.038222E-12 | -3.965564E-16 | -5.505777E-21 | 3.907528E-24 | -2.229541E-28 |
| 7 | 0 | 4.848022E-09 | 4.158133E-12 | 1.071518E-16 | -9.26675E-21 | 7.709364E-25 | -4.176635E-29 |
| 12 | 0 | -1.028517E-07 | 1.142371E-11 | 1.548505E-15 | 3.030974E-19 | -8.699782E-24 | 1.590852E-26 |
| 20 | 0 | 2.096099E-08 | 3.467669E-13 | 2.256954E-18 | -4.666722E-23 | -1.19079E-27 | 8.053524E-32 |
| 24 | 0 | -3.621224E-09 | -5.579396E-13 | 7.419379E-18 | -3.142413E-22 | 7.943315E-27 | -9.396981E-32 |
| 26 | 0 | -2.374654E-08 | 3.14142E-13 | -2.583907E-18 | 8.955907E-23 | -8.404456E-27 | 7.322317E-32 |
| 34 | 0 | 6.812835E-08 | 5.847001E-12 | -1.362069E-17 | 8.105142E-20 | -1.014027E-23 | 8.198208E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.65. The one at the object is
  calculated with the magnification.
- Field: the image field has a diameter of 27.3 mm.
- Last thickness: from the printed distance of 1000 mm between mask and wafer.
- With NA 0.65 the path difference on the axis is 0.015 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
