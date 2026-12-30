# Lithography lens with a very wide field for 158 nm, NA 0.7

- lens: US7154585B2/embodiment-6
- source: US7154585B2
- example: Embodiment 6, Table 6, in text.md
- type: lithography, lenses
- elements: 22
- surfaces: sphere, even asphere
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.7
- wavelength_um: 0.1576
- reading: AI

## Description

A four times reducing lens for making chips, by Nikon. It has 22 lenses of calcium fluoride and no
mirror. It was made for a large image field, 42.2 mm across, so that a whole chip can be exposed at
once or in wide strips. Both sides are telecentric, and some surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 157.6 nm, the wavelength of the patent: CaF2 1.559307.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 55.2615 from surface 1.
- Stop: surface 33.
- Numerical aperture at the object 0.175.
- Field: image heights up to 21.1.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 203.0634 | 22.9288 | CaF2 | asphere |
| 2 | 199.9239 | 49.3188 | air |  |
| 3 | -215.732 | 15 | CaF2 |  |
| 4 | 371.7575 | 27.3186 | air |  |
| 5 | 912.6283 | 57.3547 | CaF2 |  |
| 6 | -247.809 | 1 | air |  |
| 7 | 558.9117 | 46.7777 | CaF2 |  |
| 8 | -617.466 | 1 | air |  |
| 9 | 381.3538 | 40.1313 | CaF2 |  |
| 10 | -4542.91 | 1 | air |  |
| 11 | 309.0622 | 37.6538 | CaF2 |  |
| 12 | 1204.428 | 69.8932 | air | asphere |
| 13 | -1083.21 | 15 | CaF2 |  |
| 14 | 319.4939 | 20.2882 | air |  |
| 15 | -212.922 | 15 | CaF2 | asphere |
| 16 | 235.9633 | 22.7588 | air |  |
| 17 | -173.875 | 17.2332 | CaF2 |  |
| 18 | -1383.31 | 33.4159 | air |  |
| 19 | -86.1837 | 29.529 | CaF2 |  |
| 20 | -2785.75 | 5.6339 | air |  |
| 21 | -1834.53 | 41.1324 | CaF2 | asphere |
| 22 | -181.377 | 1 | air |  |
| 23 | -983.093 | 35.5918 | CaF2 |  |
| 24 | -274.754 | 1 | air |  |
| 25 | 675.8655 | 45.6297 | CaF2 |  |
| 26 | -545.95 | 1 | air |  |
| 27 | 1037.084 | 45.9523 | CaF2 |  |
| 28 | -425.488 | 10.1195 | air |  |
| 29 | -344.487 | 24 | CaF2 | asphere |
| 30 | -309.345 | 13.2895 | air |  |
| 31 | -571.263 | 24.106 | CaF2 |  |
| 32 | 642.3624 | 14.0052 | air |  |
| 33 | infinity | 85.5617 | air | stop |
| 34 | 382.7332 | 30.9825 | CaF2 |  |
| 35 | 1205.531 | 45.9745 | air |  |
| 36 | 264.7526 | 45.6332 | CaF2 |  |
| 37 | 1271.125 | 1.8488 | air |  |
| 38 | 221.5366 | 36.3877 | CaF2 |  |
| 39 | 453.4555 | 1.6413 | air |  |
| 40 | 176.9154 | 38.1695 | CaF2 |  |
| 41 | 534.2537 | 71.1243 | air | asphere |
| 42 | 132.3848 | 17.7337 | CaF2 |  |
| 43 | 185.7697 | 9.6193 | air | asphere |
| 44 | -597.776 | 15 | CaF2 |  |
| 45 | -3757.74 | 10 | air |  |

CaF2 is calcium fluoride with the index 1.559307.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.71565E-08 | -7.39567E-13 | 2.31594E-17 | 4.45225E-22 | -7.18557E-26 | 3.76048E-30 |
| 12 | 0 | -2.34467E-08 | -3.72976E-14 | 1.30251E-17 | 2.97746E-22 | -2.33469E-26 | 3.52366E-31 |
| 15 | 0 | -2.26925E-08 | 2.75024E-12 | 3.94054E-16 | 2.49115E-20 | -2.78491E-24 | 2.20171E-28 |
| 21 | 0 | -3.82569E-08 | 7.26765E-13 | -5.48081E-17 | 1.67564E-21 | -7.84329E-26 | 3.45289E-31 |
| 29 | 0 | -8.5191E-09 | 6.22456E-14 | -1.06075E-18 | -1.48912E-23 | 3.08241E-28 | 6.15126E-34 |
| 41 | 0 | 2.99126E-08 | -2.0808E-13 | 1.23353E-17 | 9.39268E-23 | -3.49001E-27 | 4.33883E-31 |
| 43 | 0 | -1.36725E-07 | -1.96775E-11 | -2.82153E-15 | -1.38257E-19 | 1.66066E-22 | -1.34566E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.7 |  | 0.007 | printed | text |
| image | paraxial image behind the last surface of the table |  | 10 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints C8 twice for surface 15. The first of the two is C6.
- The whole length from reticle to wafer is 1250 mm, as printed.
- Aperture: the numerical aperture 0.7 at the image is printed. The one at the object is this times
  the magnification.
- Field: the greatest image height Y0 is printed.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.02 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
