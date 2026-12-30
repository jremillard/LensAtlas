# Lithography lens with a concave mirror, 248 nm, NA 0.6

- lens: US5969882A/table-5
- source: US5969882A
- example: Table 5, in text.md
- type: lithography, mirrors and lenses
- elements: 15
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- wavelength_um: 0.2484
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 248 nm, by Nikon, from the patent
"Catadioptric optical system". The light passes six lenses, turns back at a concave mirror and
passes them again. Two plane mirrors in prisms send it to a second part of lenses. All lenses are of
quartz.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 248.4 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 61.584337 from surface 1.
- Stop: surface 38.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.2.
- Image: surface 47, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 226.39961 | 10.935 | 1.50839 |  |
| 2 | sphere | 133.58099 | 75.542159 | air |  |
| 3 | sphere | 1169.30409 | 30 | 1.50839 |  |
| 4 | sphere | -551.8922 | 0.081 | air |  |
| 5 | sphere | 361.25428 | 30 | 1.50839 |  |
| 6 | sphere | -5943.81418 | 0.1 | air |  |
| 7 | sphere | 225.16771 | 30 | 1.50839 |  |
| 8 | sphere | 682.33656 | 61.389241 | air |  |
| 9 | sphere | -507.86321 | 11.8098 | 1.50839 |  |
| 10 | sphere | 183.65506 | 185.393182 | air |  |
| 11 | sphere | 301.09677 | 40 | 1.50839 |  |
| 12 | sphere | -378.84696 | 203.117577 | air |  |
| 13 | sphere | -110.24174 | 12 | 1.50839 |  |
| 14 | sphere | -747.82409 | 20 | air |  |
| 15 | sphere | -267.3511 | -20 | mirror | concave mirror |
| 16 | sphere | -747.82409 | -12 | 1.50839 |  |
| 17 | sphere | -110.24174 | -203.117577 | air |  |
| 18 | sphere | -378.84696 | -40 | 1.50839 |  |
| 19 | sphere | 301.09677 | -185.393182 | air |  |
| 20 | sphere | 183.65506 | -11.8098 | 1.50839 |  |
| 21 | sphere | -507.86321 | -61.389241 | air |  |
| 22 | sphere | 682.33556 | -30 | 1.50839 |  |
| 23 | sphere | 225.16771 | -0.1 | air |  |
| 24 | sphere | -5943.81418 | -30 | 1.50839 |  |
| 25 | sphere | 361.25428 | -0.081 | air |  |
| 26 | sphere | -551.8922 | -30 | 1.50839 |  |
| 27 | sphere | 1169.30409 | -2 | air |  |
| 28 | sphere | infinity | 0 | 1.50839 |  |
| 29 | sphere | infinity | 75 | mirror | plane mirror |
| 30 | sphere | infinity | 100 | air |  |
| 31 | sphere | infinity | 75 | 1.50839 |  |
| 32 | sphere | infinity | -20 | mirror | plane mirror |
| 33 | sphere | infinity | -315.366289 | air |  |
| 34 | sphere | -231.46059 | -30 | 1.50839 |  |
| 35 | sphere | 1966.65571 | -84.633711 | air |  |
| 36 | sphere | infinity | -7 | 1.50839 |  |
| 37 | sphere | infinity | -5 | air |  |
| 38 | sphere | infinity | -5 | air | stop |
| 39 | sphere | -139.80277 | -25 | 1.50839 |  |
| 40 | even asphere | -262.46968 | -80.730669 | air |  |
| 41 | sphere | -109.21668 | -35 | 1.50839 |  |
| 42 | sphere | 1305.58094 | -0.1 | air |  |
| 43 | sphere | -105.8446 | -15 | 1.50839 |  |
| 44 | sphere | -80.65665 | -3 | air |  |
| 45 | sphere | -100.2121 | -58.387047 | 1.50839 |  |
| 46 | sphere | 772.99694 | -15 | air |  |
| 47 | sphere | infinity |  |  | image |

The number in the material column is the index at 248.4 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.15668E-07 | -1.2208E-12 | 1.11312E-16 | -8.63596E-21 |
| 40 | 0 | -5.68027E-08 | -1.20518E-12 | -5.59783E-17 | -8.42298E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the terms B (A6) and D (A10) of the aspheric surface 1 are printed without their minus
  signs, 0.122080*10^-11 and 0.863596*10^-20. -1.2208e-12 and -8.63596e-21 are used. Light from the
  edge of the field shows it: as printed the blur in the image is 60 micrometers there, with this
  value 0.1 micrometer.
- Aperture: the patent gives the numerical aperture at the image, 0.6. The one at the object is
  calculated with the magnification.
- Misprint: the thickness behind surface 2 is printed as 65.542159. 75.542159 is used. Only so do
  the magnification and the image distance come out right, both to five digits.
- Signs: the aspheric terms of surface 40, where the light runs against z, have the other sign here
  than in the table. With the printed sign the path difference is above 1000 wavelengths.
- Field: the largest object height is 52.8 mm, so 13.2 mm at the image.
- Straight drawing: the two plane mirrors of the prisms are plane mirror rows without the angle.
- With this correction the path difference on the axis at NA 0.6 is 0.028 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
