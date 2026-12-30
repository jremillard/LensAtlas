# Lithography lens with a very wide field for 193 nm, NA 0.7

- lens: US7154585B2/embodiment-5
- source: US7154585B2
- example: Embodiment 5, Table 5, in text.md
- type: lithography, lenses
- elements: 25
- surfaces: sphere, even asphere
- materials: fused silica, calcium fluoride, one index each
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.7
- wavelength_um: 0.1933
- reading: AI

## Description

A four times reducing lens for making chips, by Nikon. It has 25 lenses of fused silica and calcium
fluoride and no mirror. It was made for a large image field, 42.2 mm across, so that a whole chip
can be exposed at once or in wide strips. Both sides are telecentric, and some surfaces are
aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 193.3 nm, the wavelength of the patent: SiO2 1.560326 and CaF2 1.501455.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 51 from surface 1.
- Stop: surface 33.
- Numerical aperture at the object 0.175.
- Field: image heights up to 21.1.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 213.222 | 38.539 | SiO2 |  |
| 2 | -1490.37 | 1 | air |  |
| 3 | 438.51 | 22.96 | SiO2 |  |
| 4 | -5521.85 | 1 | air |  |
| 5 | 333.571 | 13 | SiO2 |  |
| 6 | 177.45 | 4.161 | air | asphere |
| 7 | 199.366 | 13.275 | SiO2 |  |
| 8 | 138.57 | 44.632 | air |  |
| 9 | -161.84 | 13 | SiO2 |  |
| 10 | 223.766 | 44.902 | air |  |
| 11 | -143.814 | 13 | SiO2 |  |
| 12 | -298.377 | 1.704 | air |  |
| 13 | -334.582 | 13 | SiO2 | asphere |
| 14 | -334.916 | 11.743 | air |  |
| 15 | -4047.28 | 57.701 | SiO2 |  |
| 16 | -201.085 | 1 | air |  |
| 17 | -1435.55 | 40.566 | SiO2 |  |
| 18 | -302.6 | 21.438 | air |  |
| 19 | 262.122 | 54.652 | SiO2 |  |
| 20 | -11336.6 | 1 | air |  |
| 21 | 196.075 | 53.198 | CaF2 |  |
| 22 | 3379.244 | 10.47 | air |  |
| 23 | 369.741 | 13 | SiO2 |  |
| 24 | 153.333 | 40.357 | air |  |
| 25 | -303.585 | 13 | SiO2 | asphere |
| 26 | 159.474 | 35.089 | air |  |
| 27 | -234.626 | 13 | SiO2 | asphere |
| 28 | 270.159 | 38.992 | air |  |
| 29 | -165.469 | 35.787 | SiO2 |  |
| 30 | -196.726 | 13 | air |  |
| 31 | -735.265 | 37.631 | CaF2 | asphere |
| 32 | -216.484 | 8 | air |  |
| 33 | infinity | 8 | air | stop |
| 34 | -2040.79 | 53.321 | SiO2 |  |
| 35 | -225.458 | 6.842 | air |  |
| 36 | 552.343 | 57.58 | SiO2 |  |
| 37 | -414.088 | 13 | air |  |
| 38 | -300 | 27 | SiO2 |  |
| 39 | -1036.55 | 16.153 | air |  |
| 40 | -1325.08 | 46.394 | SiO2 |  |
| 41 | -376.256 | 1 | air |  |
| 42 | 300 | 41.497 | SiO2 |  |
| 43 | 454.03 | 1 | air | asphere |
| 44 | 185.557 | 48.502 | SiO2 |  |
| 45 | 970.728 | 1.204 | air | asphere |
| 46 | 374.033 | 20.165 | SiO2 |  |
| 47 | 120.058 | 9.825 | air |  |
| 48 | 144.788 | 48.299 | CaF2 |  |
| 49 | 100.193 | 1 | air |  |
| 50 | 74.978 | 63 | CaF2 |  |
| 51 | 412.784 | 11.422 | air |  |

SiO2 is fused silica with the index 1.560326; CaF2 is calcium fluoride with the index 1.501455.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -3.40666E-08 | -3.20328E-14 | -8.86363E-18 | 3.77243E-21 | -4.03299E-25 |
| 13 | 0 | -1.15164E-08 | -1.29368E-13 | 1.53108E-18 | -4.0082E-23 | 8.93904E-27 |
| 25 | 0 | -6.10648E-08 | 5.2501E-12 | -5.04609E-17 | -6.96687E-21 | 2.72899E-25 |
| 27 | 0 | -5.58894E-08 | -4.928E-12 | -4.80602E-17 | -6.23444E-21 | -7.11183E-25 |
| 31 | 0 | -1.19246E-08 | 4.35184E-13 | -3.97771E-18 | 2.05602E-22 | -9.42057E-28 |
| 43 | 0 | -1.05535E-09 | -9.24566E-14 | -2.40759E-18 | -1.53687E-22 | 5.90155E-27 |
| 45 | 0 | -1.08578E-08 | 1.30055E-12 | -3.12792E-17 | 5.26315E-22 | -4.63864E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.7 |  | 0.007 | printed | text |
| image | paraxial image behind the last surface of the table |  | 11.422 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Correction: the radius of surface 37 is printed as 414.088. Only -414.088 works.
- The whole length from reticle to wafer is 1250 mm, as printed.
- Aperture: the numerical aperture 0.7 at the image is printed. The one at the object is this times
  the magnification.
- Field: the greatest image height Y0 is printed.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.02 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
