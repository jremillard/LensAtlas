# Lithography lens with a very wide field for 248 nm, NA 0.63

- lens: US7154585B2/embodiment-1
- source: US7154585B2
- example: Embodiment 1, Table 1, in text.md
- type: lithography, lenses
- elements: 23
- surfaces: sphere, even asphere
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.63
- wavelength_um: 0.2484
- reading: AI

## Description

A four times reducing lens for making chips, by Nikon. It has 23 lenses of fused silica and no
mirror. It was made for a large image field, 42.2 mm across, so that a whole chip can be exposed at
once or in wide strips. Both sides are telecentric, and some surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 248.4 nm, the wavelength of the patent: SiO2 1.50839.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 85.356 from surface 1.
- Stop: surface 29.
- Numerical aperture at the object 0.1575.
- Field: image heights up to 21.1.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 336.044 | 37.114 | SiO2 |  |
| 2 | -615.588 | 1 | air |  |
| 3 | 316.94 | 33.74 | SiO2 |  |
| 4 | -989.58 | 1 | air |  |
| 5 | 359.629 | 30.296 | SiO2 |  |
| 6 | 159.197 | 30.838 | air | asphere |
| 7 | -337.919 | 15 | SiO2 |  |
| 8 | 156.559 | 49.488 | air |  |
| 9 | -124.689 | 15 | SiO2 |  |
| 10 | 1160.675 | 36.007 | air |  |
| 11 | -2954.93 | 51.128 | SiO2 |  |
| 12 | -209.121 | 1 | air |  |
| 13 | 2955.769 | 55.617 | SiO2 |  |
| 14 | -271.245 | 1.906 | air |  |
| 15 | 274.463 | 51.753 | SiO2 |  |
| 16 | infinity | 1 | air |  |
| 17 | 324.91 | 40.148 | SiO2 |  |
| 18 | infinity | 1 | air |  |
| 19 | 195.148 | 28.434 | SiO2 |  |
| 20 | 274.486 | 31.28 | air | asphere |
| 21 | -989.419 | 15 | SiO2 |  |
| 22 | 117.522 | 43.78 | air |  |
| 23 | -183.081 | 15 | SiO2 |  |
| 24 | 257.814 | 36.097 | air | asphere |
| 25 | -136.607 | 33.693 | SiO2 |  |
| 26 | -3057.79 | 3.802 | air |  |
| 27 | -1540.04 | 47.077 | SiO2 |  |
| 28 | -207.905 | 10.539 | air |  |
| 29 | infinity | 4.66 | air | stop |
| 30 | 2195.041 | 42.729 | SiO2 |  |
| 31 | -290.604 | 1 | air |  |
| 32 | 488.043 | 44.596 | SiO2 |  |
| 33 | -776.102 | 26.234 | air |  |
| 34 | -290.901 | 27.5 | SiO2 |  |
| 35 | -487.976 | 1.919 | air |  |
| 36 | 478.702 | 42.713 | SiO2 |  |
| 37 | -1180.72 | 4.283 | air |  |
| 38 | 295.558 | 41.897 | SiO2 |  |
| 39 | 2379.702 | 1.727 | air |  |
| 40 | 191.779 | 40.82 | SiO2 |  |
| 41 | 501.27 | 52.63 | air |  |
| 42 | 271.114 | 29.675 | SiO2 |  |
| 43 | 966.299 | 14.707 | air | asphere |
| 44 | -1253.62 | 16.248 | SiO2 |  |
| 45 | 87.496 | 1 | air |  |
| 46 | 70.339 | 39.582 | SiO2 |  |
| 47 | 616.178 | 12.9803 | air |  |

SiO2 is fused silica with the index 1.50839.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 6 | 0 | -3.203E-08 | -1.328E-12 | -5.453E-17 | 1.835E-21 | -4.429E-25 | 1.261E-29 |
| 20 | 0 | -7.24E-09 | 1.661E-14 | 2.382E-18 | -6.976E-23 | 6.623E-27 | 0 |
| 24 | 0 | 4.238E-08 | -2.311E-12 | -2.642E-17 | 4.774E-21 | 0 | 0 |
| 43 | 0 | 3.673E-08 | 4.457E-13 | 2.793E-17 | -3.313E-21 | 4.111E-25 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.63 |  | 0.0063 | printed | text |
| image | paraxial image behind the last surface of the table |  | 12.9803 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Correction: the radius of surface 23 is printed as 183.081. Only -183.081 works.
- The whole length from reticle to wafer is 1250 mm, as printed.
- Aperture: the numerical aperture 0.63 at the image is printed. The one at the object is this times
  the magnification.
- Field: the greatest image height Y0 is printed.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
