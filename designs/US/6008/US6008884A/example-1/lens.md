# US6008884A, example 1: lens for printing chips with ultraviolet light, NA 0.75

- lens: US6008884A/example-1
- source: US6008884A
- example: Working example 1, in text.md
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
and 2 surfaces are aspheric. The numerical aperture on the wafer is 0.75.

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
| 1 | -552.07638 | 18 | 1.50839 |  |
| 2 | 265.90878 | 3.120094 | air |  |
| 3 | 303.56674 | 25.392455 | 1.50839 |  |
| 4 | -350.79337 | 0.5 | air |  |
| 5 | 290.31959 | 23.811936 | 1.50839 |  |
| 6 | -624.97721 | 0.5 | air |  |
| 7 | 312.56146 | 21.494338 | 1.50839 |  |
| 8 | -797.18857 | 0.5 | air |  |
| 9 | 261.54552 | 29.172376 | 1.50839 |  |
| 10 | 125.42248 | 18.785151 | air |  |
| 11 | 624.94963 | 13 | 1.50839 |  |
| 12 | 168.74192 | 19.57306 | air |  |
| 13 | -425.29079 | 13 | 1.50839 |  |
| 14 | 305.76133 | 20.876454 | air |  |
| 15 | -199.33811 | 13 | 1.50839 |  |
| 16 | 856.4716 | 28.817472 | air |  |
| 17 | -133.8855 | 13.515883 | 1.50839 |  |
| 18 | -1224.09463 | 12.256929 | air |  |
| 19 | -424.87732 | 25.795588 | 1.50839 |  |
| 20 | -190.54844 | 1.165877 | air |  |
| 21 | -1188.77588 | 34.579068 | 1.50839 |  |
| 22 | -245.12631 | 0.5 | air |  |
| 23 | -17375.736 | 39.303374 | 1.50839 |  |
| 24 | -300 | 0.5 | air |  |
| 25 | 619.48904 | 39.230416 | 1.50839 |  |
| 26 | -600 | 0.5 | air |  |
| 27 | 333.78553 | 38.548189 | 1.50839 |  |
| 28 | -3403.39561 | 0.834915 | air |  |
| 29 | 200 | 35.678083 | 1.50839 |  |
| 30 | 595.18114 | 18.729269 | air |  |
| 31 | 1345.40672 | 15.064622 | 1.50839 |  |
| 32 | 150.40751 | 33.035337 | air |  |
| 33 | -2376.89219 | 13.177083 | 1.50839 |  |
| 34 | 153.73077 | 46.252835 | air | asphere |
| 35 | -154.61578 | 13.177083 | 1.50839 |  |
| 36 | -693.63984 | 27.484948 | air |  |
| 37 | -151.27474 | 23.185494 | 1.50839 |  |
| 38 | -41891.41764 | 18.186222 | air |  |
| 39 | -780.08694 | 25.875 | 1.50839 | asphere |
| 40 | -216.11014 | 2.191161 | air |  |
| 41 | infinity | 12.65 | air | stop |
| 42 | 11593.32693 | 39.563021 | 1.50839 |  |
| 43 | -286.19552 | 0.5 | air |  |
| 44 | 449.04044 | 49.37387 | 1.50839 |  |
| 45 | -449.10638 | 19.592109 | air |  |
| 46 | -285.87741 | 21.961806 | 1.50839 |  |
| 47 | -400 | 4.52594 | air |  |
| 48 | 404.59626 | 28.919442 | 1.50839 |  |
| 49 | 2500 | 3.401017 | air |  |
| 50 | 278.77327 | 34.590495 | 1.50839 |  |
| 51 | 1210.33063 | 0.5 | air |  |
| 52 | 161 | 37.613837 | 1.50839 |  |
| 53 | 344.55156 | 1.726253 | air |  |
| 54 | 149.63156 | 28.524224 | 1.50839 |  |
| 55 | 292.14056 | 9.604067 | air |  |
| 56 | 550 | 13 | 1.50839 |  |
| 57 | 88.88938 | 27.5 | air |  |
| 58 | 85.56699 | 65.287238 | 1.50839 |  |
| 59 | 492.74526 | 12.80597 | air |  |

Materials are the index alone. The patent does not name the glass; the index is that of fused
silica.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 34 | 0.090293 | -6.97976E-09 | -5.81788E-13 | -2.38374E-17 | -6.34191E-22 | 0 | 0 | 0 |
| 39 | 4.380884 | -1.97323E-09 | 4.51378E-14 | -1.51975E-18 | 1.74755E-22 | -7.41606E-27 | 1.43029E-31 | -3.90455E-37 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.25 |  | 0.001 | printed | table |
| bf | distance from the last surface to the image |  | 12.80597 | mm | 0.05 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Length from object to image: printed 1200 mm, sum of the table 1199.950 mm.
- The patent prints the numerical aperture at the image, 0.75. The one at the object is this times
  the magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
