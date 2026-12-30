# Lithography lens with mirrors, 157 nm, NA 0.75, table 5

- lens: US6665126B2/embodiment-5
- source: US6665126B2
- example: Table 5, in text.md
- type: lithography, mirrors and lenses
- elements: 21
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.75
- wavelength_um: 0.15713
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 157 nm, by Zeiss, from the patent
"Projection exposure lens with aspheric elements". Flat mirrors fold the light to a concave mirror
and back.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 157.1 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 34 from surface 1.
- Stop: surface 37.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.7.
- Image: surface 48, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 326.89134 | 18 | 1.559710 |  |
| 2 | sphere | 7134.752 | 91 | air |  |
| 3 | sphere | infinity | 438.917225 | air |  |
| 4 | sphere | infinity | 0 | air |  |
| 5 | sphere | 386.39605 | 22 | 1.559710 |  |
| 6 | sphere | 3173.108 | 23 | air |  |
| 7 | sphere | -263.73446 | 13 | 1.559710 |  |
| 8 | sphere | 1274.997 | 36.757293 | air |  |
| 9 | sphere | -173.05552 | 14 | 1.559710 |  |
| 10 | sphere | -398.57456 | 12.32563 | air |  |
| 11 | sphere | infinity | 1e-05 | mirror | plane mirror |
| 12 | sphere | 246.26462 | 12.32563 | mirror | mirror |
| 13 | sphere | 398.57456 | 14 | 1.559710 |  |
| 14 | sphere | 173.05552 | 36.757293 | air |  |
| 15 | sphere | -1274.997 | 13 | 1.559710 |  |
| 16 | sphere | 263.73446 | 23 | air |  |
| 17 | sphere | -3173.108 | 22 | 1.559710 |  |
| 18 | sphere | -386.39605 | 0 | air |  |
| 19 | sphere | infinity | 435.917225 | air |  |
| 20 | sphere | infinity | 78.197752 | air |  |
| 21 | sphere | infinity | 60 | air |  |
| 22 | sphere | infinity | -0.037541 | air |  |
| 23 | even asphere | 305.29233 | 35 | 1.559710 |  |
| 24 | sphere | -609.90977 | 175 | air |  |
| 25 | sphere | -211.27437 | 20 | 1.559710 |  |
| 26 | sphere | -296.9343 | 1 | air |  |
| 27 | sphere | 918.04784 | 32 | 1.559710 |  |
| 28 | sphere | -450.01625 | 10.220682 | air |  |
| 29 | sphere | 211.00994 | 35.000041 | 1.559710 |  |
| 30 | even asphere | 147.86638 | 291.880529 | air |  |
| 31 | sphere | 302.52916 | 14.999813 | 1.559710 |  |
| 32 | sphere | 182.15262 | 32.488787 | air |  |
| 33 | sphere | 325.54311 | 32 | 1.559710 |  |
| 34 | sphere | -472.69366 | 3.402424 | air |  |
| 35 | sphere | 132.72874 | 19.621815 | 1.559710 |  |
| 36 | even asphere | 197.27963 | 19.825 | air |  |
| 37 | sphere | infinity | 30.9762 | air | stop |
| 38 | sphere | 1247.889 | 21 | 1.559710 |  |
| 39 | sphere | -441.06952 | 1 | air |  |
| 40 | sphere | 106.43847 | 30.279452 | 1.559710 |  |
| 41 | sphere | 390.31325 | 17.37673 | air |  |
| 42 | sphere | -262.38753 | 10 | 1.559710 |  |
| 43 | sphere | 8245.04 | 1 | air |  |
| 44 | sphere | 105.22412 | 35.374148 | 1.559710 |  |
| 45 | sphere | 380.8693 | 1 | air |  |
| 46 | sphere | 131.60165 | 36.324916 | 1.559710 |  |
| 47 | even asphere | -9747.897 | 12.069889 | air |  |
| 48 | sphere | infinity |  |  | image |

The number in the material column is the index at 157.1 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 23 | 0 | -9.83943E-09 | 1.97982E-14 | 3.31141E-18 | -5.46921E-22 | 4.76298E-26 | -1.65982E-30 |
| 30 | 0 | 1.02239E-08 | 3.75361E-13 | 2.02452E-17 | -1.58059E-23 | 1.05932E-25 | -7.46588E-31 |
| 36 | 0 | 1.32547E-08 | 1.96227E-13 | 4.95156E-18 | 1.79425E-22 | 6.81679E-26 | 4.39118E-30 |
| 47 | 0 | 1.79402E-07 | -3.98734E-11 | -2.17607E-14 | 6.8463E-17 | -7.03555E-20 | 2.662E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.2 |  | 0.0008 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.75. The one at the object is
  calculated with the magnification.
- Index: not printed. 1.559710 for calcium fluoride at 157.13 nm is used.
- Field: a slit of 22 x 7 mm, 4.62 mm off the axis at the image.
- Straight drawing: the folding mirrors stand at an angle in the patent. The table has them straight
  on one axis.
- With NA 0.75 the path difference on the axis is 0.048 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
