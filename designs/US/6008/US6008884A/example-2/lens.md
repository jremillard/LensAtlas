# US6008884A, example 2: lens for printing chips with ultraviolet light, NA 0.75

- lens: US6008884A/example-2
- source: US6008884A
- example: Working example 2, in text.md
- type: lithography, lenses
- elements: 29
- surfaces: sphere, even asphere
- materials: index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.75
- wavelength_um: 0.2484
- reading: AI

## Description

A lens for wafer exposure at 248.4 nm that reduces a mask 4 times. All 29 lenses are of fused silica
and 3 surfaces are aspheric. The numerical aperture on the wafer is 0.75.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 60 from surface 1.
- Stop: surface 41.
- Numerical aperture at the object 0.1875.
- Field: image heights up to 14.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -417.40181 | 18 | 1.50839 |  |
| 2 | 294.54444 | 3.333675 | air |  |
| 3 | 334.4587 | 24.993761 | 1.50839 |  |
| 4 | -339.46258 | 0.5 | air |  |
| 5 | 388.46405 | 22.695257 | 1.50839 |  |
| 6 | -475.96837 | 0.5 | air |  |
| 7 | 261.49728 | 22.822544 | 1.50839 |  |
| 8 | -1115.97742 | 0.5 | air |  |
| 9 | 212.83142 | 29.172376 | 1.50839 |  |
| 10 | 124.37798 | 17.392876 | air |  |
| 11 | 398.03023 | 13 | 1.50839 |  |
| 12 | 147.41084 | 19.332678 | air |  |
| 13 | -791.18158 | 13 | 1.50839 |  |
| 14 | 201.19761 | 21.9224 | air |  |
| 15 | -247.90314 | 13 | 1.50839 |  |
| 16 | 465.71573 | 30.747889 | air | asphere |
| 17 | -130.57945 | 13.011599 | 1.50839 |  |
| 18 | -934.63444 | 12.339136 | air |  |
| 19 | -407.40602 | 25.381972 | 1.50839 |  |
| 20 | -188.40893 | 1.223561 | air |  |
| 21 | -1400.47996 | 34.176948 | 1.50839 |  |
| 22 | -252.53836 | 0.5 | air |  |
| 23 | -17379.23724 | 39.131937 | 1.50839 |  |
| 24 | -300 | 0.5 | air |  |
| 25 | 606.80606 | 39.230416 | 1.50839 |  |
| 26 | -600 | 0.5 | air |  |
| 27 | 353.9651 | 38.782843 | 1.50839 |  |
| 28 | -2125.1137 | 2.168618 | air |  |
| 29 | 208.12823 | 34.974979 | 1.50839 |  |
| 30 | 681.68307 | 18.20499 | air |  |
| 31 | 1293.20817 | 14.08704 | 1.50839 |  |
| 32 | 150.44667 | 33.112502 | air |  |
| 33 | -2376.89219 | 13.177083 | 1.50839 |  |
| 34 | 157.22015 | 46.101506 | air | asphere |
| 35 | -155.71365 | 13.177083 | 1.50839 |  |
| 36 | -849.18622 | 27.476866 | air |  |
| 37 | -152.68796 | 20.775187 | 1.50839 |  |
| 38 | -8671.6972 | 16.726849 | air |  |
| 39 | -661.58711 | 25.875 | 1.50839 | asphere |
| 40 | -204.76811 | 2.156136 | air |  |
| 41 | infinity | 12.65 | air | stop |
| 42 | 5120.1444 | 41.798891 | 1.50839 |  |
| 43 | -294.95271 | 0.5 | air |  |
| 44 | 446.90928 | 49.37387 | 1.50839 |  |
| 45 | -451.259 | 18.201385 | air |  |
| 46 | -280.36427 | 21.961806 | 1.50839 |  |
| 47 | -400 | 4.804497 | air |  |
| 48 | 387.56604 | 34.446973 | 1.50839 |  |
| 49 | 2500 | 4.429387 | air |  |
| 50 | 273.26334 | 35.779749 | 1.50839 |  |
| 51 | 1264.70932 | 0.5 | air |  |
| 52 | 161 | 35.902736 | 1.50839 |  |
| 53 | 324.49673 | 0.5 | air |  |
| 54 | 144.97966 | 30.031914 | 1.50839 |  |
| 55 | 292.80624 | 9.28871 | air |  |
| 56 | 550 | 13 | 1.50839 |  |
| 57 | 88.32098 | 26.733677 | air |  |
| 58 | 86.45884 | 61.662542 | 1.50839 |  |
| 59 | 502.09604 | 14.728158 | air |  |

Materials are the index alone. The patent does not name the glass; the index is that of fused
silica.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 16 | -2.932132 | -2.64382E-09 | -6.78762E-13 | -8.36895E-18 | -5.37613E-22 | 0 | 0 | 0 |
| 34 | 0.122316 | -7.47792E-09 | -5.77389E-13 | -2.56679E-17 | -2.56545E-22 | 0 | 0 | 0 |
| 39 | 2.181635 | -1.08977E-09 | 1.54837E-14 | -1.07182E-18 | 9.35404E-23 | 1.74717E-27 | -3.88438E-31 | 1.18356E-35 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.25 |  | 0.001 | printed | table |
| bf | distance from the last surface to the image |  | 14.728158 | mm | 0.05 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Length from object to image: printed 1200 mm, sum of the table 1200.000 mm.
- The patent prints the numerical aperture at the image, 0.75. The one at the object is this times
  the magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
