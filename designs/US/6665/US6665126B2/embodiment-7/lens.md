# Lithography lens with mirrors, 157 nm, NA 0.75, table 7

- lens: US6665126B2/embodiment-7
- source: US6665126B2
- example: Table 7, in text.md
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
- Stop: surface 35.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.7.
- Image: surface 48, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 301.23036 | 18 | 1.559710 |  |
| 2 | even asphere | 9024.85717 | 91 | air |  |
| 3 | sphere | infinity | 372.485723 | air |  |
| 4 | sphere | infinity | 0 | air |  |
| 5 | sphere | 329.2439 | 22 | 1.559710 |  |
| 6 | sphere | 710.76999 | 19.293465 | air |  |
| 7 | sphere | -293.87906 | 13 | 1.559710 |  |
| 8 | sphere | -968.05522 | 32.14545 | air |  |
| 9 | sphere | -127.26575 | 14 | 1.559710 |  |
| 10 | sphere | -404.63828 | 12.941473 | air |  |
| 11 | sphere | infinity | 1e-05 | mirror | plane mirror |
| 12 | sphere | 219.31121 | 12.941473 | mirror | mirror |
| 13 | sphere | 404.63828 | 14 | 1.559710 |  |
| 14 | sphere | 127.26575 | 32.14545 | air |  |
| 15 | sphere | 968.05522 | 13 | 1.559710 |  |
| 16 | sphere | 293.87906 | 19.293465 | air |  |
| 17 | sphere | -710.76999 | 22 | 1.559710 |  |
| 18 | sphere | -329.2439 | 0 | air |  |
| 19 | sphere | infinity | 369.485723 | air |  |
| 20 | sphere | infinity | 95.01313 | air |  |
| 21 | sphere | infinity | 60 | air |  |
| 22 | sphere | infinity | -0.037541 | air |  |
| 23 | sphere | 1056.88268 | 35 | 1.559710 |  |
| 24 | sphere | -406.34822 | 175 | air |  |
| 25 | sphere | -271.71671 | 20 | 1.559710 |  |
| 26 | sphere | -344.2464 | 1 | air |  |
| 27 | sphere | 766.12486 | 32 | 1.559710 |  |
| 28 | sphere | -1402.78472 | 10.220682 | air |  |
| 29 | sphere | 385.79357 | 35.000041 | 1.559710 |  |
| 30 | even asphere | 559.312 | 341.919072 | air |  |
| 31 | sphere | 232.53878 | 14.999813 | 1.559710 |  |
| 32 | sphere | 151.97593 | 32.488787 | air |  |
| 33 | sphere | 240.71208 | 32 | 1.559710 |  |
| 34 | sphere | 2495.46807 | 115.579649 | air |  |
| 35 | sphere | infinity | -10.1611 | air | stop |
| 36 | sphere | 153.92754 | 19.621815 | 1.559710 |  |
| 37 | even asphere | 131.5632 | 5.507542 | air |  |
| 38 | sphere | 132.44534 | 30.378652 | 1.559710 |  |
| 39 | sphere | 1119.94416 | 20.794473 | air |  |
| 40 | sphere | 120.32786 | 33.748154 | 1.559710 |  |
| 41 | sphere | -709.67342 | 11.965434 | air |  |
| 42 | sphere | -214.74768 | 7.5 | 1.559710 |  |
| 43 | sphere | 3292.437 | 1 | air |  |
| 44 | sphere | 108.37386 | 35.374148 | 1.559710 |  |
| 45 | sphere | 453.20106 | 1 | air |  |
| 46 | sphere | 118.78841 | 36.324916 | 1.559710 |  |
| 47 | even asphere | -564.84518 | 12.070427 | air |  |
| 48 | sphere | infinity |  |  | image |

The number in the material column is the index at 157.1 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -7.79174E-09 | 2.28326E-13 | 6.62071E-18 | -2.78267E-21 | 3.2123E-25 | -1.33467E-29 |
| 30 | 0 | 4.30988E-09 | 5.79328E-15 | 8.60442E-19 | -6.44328E-23 | 3.62692E-27 | -7.05924E-32 |
| 37 | 0 | 2.9813E-08 | 5.55237E-13 | 8.29224E-18 | 1.02908E-21 | -5.19344E-25 | 6.90328E-29 |
| 47 | 0 | 1.92521E-07 | -2.49999E-11 | -6.34108E-14 | 1.47998E-16 | -1.27297E-19 | 4.06332E-23 |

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
- With NA 0.75 the path difference on the axis is 0.07 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
