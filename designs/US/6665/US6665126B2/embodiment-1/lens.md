# Lithography lens with mirrors, 193 nm, NA 0.7, table 1

- lens: US6665126B2/embodiment-1
- source: US6665126B2
- example: Table 1, in text.md
- type: lithography, mirrors and lenses
- elements: 31
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.7
- wavelength_um: 0.19331
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 193 nm, by Zeiss, from the patent
"Projection exposure lens with aspheric elements". Flat mirrors fold the light to a concave mirror
and back.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 193.3 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 35 from surface 1.
- Stop: surface 53.
- Numerical aperture at the object 0.175.
- Field: image heights up to 17.8.
- Image: surface 66, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 534.41573 | 16 | 1.560289 |  |
| 2 | sphere | -2605.52657 | 82 | air |  |
| 3 | sphere | infinity | 423.37756 | air |  |
| 4 | sphere | infinity | 0 | air |  |
| 5 | sphere | 524.0878 | 50 | 1.560289 |  |
| 6 | sphere | 903.64667 | 44.861212 | air |  |
| 7 | sphere | -263.10576 | 15 | 1.560289 |  |
| 8 | even asphere | -1376.18978 | 33.775444 | air |  |
| 9 | sphere | -209.43665 | 15 | 1.560289 |  |
| 10 | sphere | -400.74819 | 12.442047 | air |  |
| 11 | sphere | infinity | 1e-05 | mirror | plane mirror |
| 12 | sphere | 278.05481 | 12.442047 | mirror | mirror |
| 13 | sphere | 400.74819 | 15 | 1.560289 |  |
| 14 | sphere | 209.43665 | 33.775444 | air |  |
| 15 | even asphere | 1376.18978 | 15 | 1.560289 |  |
| 16 | sphere | 263.10576 | 44.861212 | air |  |
| 17 | sphere | -903.64667 | 50 | 1.560289 |  |
| 18 | sphere | -524.0878 | 449.719482 | air |  |
| 19 | sphere | infinity | 0 | air |  |
| 20 | sphere | infinity | 63.77886 | air |  |
| 21 | sphere | 367.04203 | 39.381898 | 1.560289 |  |
| 22 | sphere | -813.93537 | 12.355245 | air |  |
| 23 | sphere | 862.20789 | 26.902539 | 1.560289 |  |
| 24 | sphere | -2189.11598 | 19.27129 | air |  |
| 25 | sphere | -280.32916 | 23.514083 | 1.560289 |  |
| 26 | sphere | 551.01352 | 7.025237 | air |  |
| 27 | sphere | 1073.23821 | 46.193223 | 1.560289 |  |
| 28 | sphere | -393.66672 | 1 | air |  |
| 29 | sphere | 942.8633 | 31.837703 | 1.560289 |  |
| 30 | sphere | -734.28385 | 17.595477 | air |  |
| 31 | sphere | 471.84849 | 34.925052 | 1.560289 |  |
| 32 | sphere | 223.3264 | 54.276947 | air |  |
| 33 | sphere | -238.14826 | 16.480387 | 1.560289 |  |
| 34 | sphere | -432.42551 | 1 | air |  |
| 35 | sphere | 846.35305 | 38.186692 | 1.560289 |  |
| 36 | sphere | -382.59164 | 135.289717 | air |  |
| 37 | sphere | 431.86893 | 43.207971 | 1.560289 |  |
| 38 | sphere | 14250.66524 | 1 | air |  |
| 39 | sphere | 290.44991 | 15.4597 | 1.560289 |  |
| 40 | sphere | 183.43506 | 56.245505 | air |  |
| 41 | sphere | -238.71906 | 28.322086 | 1.560289 |  |
| 42 | sphere | -689.3337 | 114.792439 | air |  |
| 43 | sphere | -429.48801 | 28.350285 | 1.560289 |  |
| 44 | sphere | -258.98856 | 1 | air |  |
| 45 | sphere | 398.85931 | 39.84141 | 1.560289 |  |
| 46 | sphere | 230.04262 | 11 | air |  |
| 47 | sphere | 324.8164 | 49.875208 | 1.560289 |  |
| 48 | sphere | -854.01841 | 1 | air |  |
| 49 | sphere | 221.87147 | 18.94221 | 1.560289 |  |
| 50 | sphere | 167.65528 | 16.891234 | air |  |
| 51 | sphere | 253.72485 | 28.225022 | 1.560289 |  |
| 52 | sphere | 7134.26986 | 0.790361 | air |  |
| 53 | sphere | infinity | 5.370968 | air | stop |
| 54 | sphere | 156.41574 | 37.458696 | 1.560289 |  |
| 55 | sphere | 425.02539 | 13.790057 | air |  |
| 56 | sphere | 2532.66232 | 21.354413 | 1.560289 |  |
| 57 | sphere | -487.11572 | 0.1 | air |  |
| 58 | sphere | -754.17801 | 35.849436 | 1.560289 |  |
| 59 | sphere | 117.83998 | 10.99619 | air |  |
| 60 | sphere | 174.6275 | 35.656142 | 1.560289 |  |
| 61 | sphere | -1054.34644 | 0.1 | air |  |
| 62 | sphere | 110.0526 | 64.8204 | 1.501436 |  |
| 63 | sphere | 4815.31686 | 0.1 | air |  |
| 64 | sphere | 241.11586 | 26.8469 | 1.501436 |  |
| 65 | sphere | -465.81838 | 14.164338 | air |  |
| 66 | sphere | infinity |  |  | image |

The number in the material column is the index at 193.3 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 9.83295E-11 | 1.56925E-15 | 6.60351E-21 |
| 15 | 0 | -9.83295E-11 | -1.56925E-15 | -6.60351E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.7. The one at the object is
  calculated with the magnification.
- Index: not printed. 1.560289 for quartz glass and 1.501436 for calcium fluoride at 193.3 nm are
  used.
- Field: a slit of 30 x 7 mm, 6 mm off the axis at the image.
- Straight drawing: the folding mirrors stand at an angle in the patent. The table has them straight
  on one axis.
- With NA 0.7 the path difference on the axis is 0.067 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
