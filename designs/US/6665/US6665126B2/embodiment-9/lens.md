# Lithography lens with mirrors, 157 nm, NA 0.75, table 9

- lens: US6665126B2/embodiment-9
- source: US6665126B2
- example: Table 9, in text.md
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
- Stop: surface 38.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.7.
- Image: surface 49, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 251.3873 | 38.497396 | 1.559710 |  |
| 2 | even asphere | 603.00415 | 90 | air |  |
| 3 | sphere | infinity | 460.459734 | air |  |
| 4 | sphere | infinity | 0 | air |  |
| 5 | sphere | -258.5964 | 22 | 1.559710 |  |
| 6 | sphere | -515.99269 | 26.483445 | air |  |
| 7 | sphere | -403.6314 | 13 | 1.559710 |  |
| 8 | sphere | -928.08447 | 37.9519 | air |  |
| 9 | sphere | -173.01949 | 14 | 1.559710 |  |
| 10 | even asphere | -289.04453 | 3.607524 | air |  |
| 11 | sphere | infinity | 1e-05 | mirror | plane mirror |
| 12 | even asphere | 267.3015 | 3.607524 | mirror | mirror |
| 13 | even asphere | 289.04453 | 14 | 1.559710 |  |
| 14 | sphere | 173.01949 | 37.9519 | air |  |
| 15 | sphere | 928.08447 | 13 | 1.559710 |  |
| 16 | sphere | 403.6314 | 26.483445 | air |  |
| 17 | sphere | 515.99269 | 22 | 1.559710 |  |
| 18 | sphere | 258.5964 | 0 | air |  |
| 19 | sphere | infinity | 447.459734 | air |  |
| 20 | sphere | infinity | 60 | air |  |
| 21 | sphere | infinity | 15.356414 | air |  |
| 22 | sphere | infinity | 40 | air |  |
| 23 | sphere | infinity | 0 | air |  |
| 24 | sphere | 633.39437 | 35 | 1.559710 |  |
| 25 | sphere | -347.37162 | 119.686124 | air |  |
| 26 | sphere | -211.26446 | 20 | 1.559710 |  |
| 27 | sphere | -237.58727 | 1.055156 | air |  |
| 28 | sphere | 550.08434 | 40 | 1.559710 |  |
| 29 | sphere | -612.80061 | 40.249917 | air |  |
| 30 | sphere | -201.71052 | 35 | 1.559710 |  |
| 31 | sphere | -322.7056 | 321.354243 | air |  |
| 32 | sphere | -585.62058 | 9.084229 | 1.559710 |  |
| 33 | even asphere | 367.5956 | 18.890606 | air |  |
| 34 | sphere | 1167.4484 | 32 | 1.559710 |  |
| 35 | sphere | -274.28444 | 43.654547 | air |  |
| 36 | sphere | 189.47888 | 45 | 1.559710 |  |
| 37 | sphere | 724.11587 | 12.838681 | air |  |
| 38 | sphere | infinity | 29.998948 | air | stop |
| 39 | sphere | 299.02718 | 33.232875 | 1.559710 |  |
| 40 | sphere | 1469.50622 | 12.57483 | air |  |
| 41 | sphere | 161.1086 | 31.660134 | 1.559710 |  |
| 42 | sphere | 1679.93121 | 12.291388 | air |  |
| 43 | even asphere | -1595.69234 | 44.999319 | 1.559710 |  |
| 44 | sphere | -574.39812 | 1 | air |  |
| 45 | sphere | 105.01287 | 35.374148 | 1.559710 |  |
| 46 | sphere | 447.38323 | 1 | air |  |
| 47 | sphere | 518.28016 | 36.324916 | 1.559710 |  |
| 48 | even asphere | -590.37066 | 12.07007 | air |  |
| 49 | sphere | infinity |  |  | image |

The number in the material column is the index at 157.1 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.24195E-08 | -2.0105E-13 | 1.36116E-18 | -3.69989E-22 | 5.71614E-26 | -3.00137E-30 |
| 10 | 0 | -4.39665E-09 | 4.42003E-14 | 1.81557E-18 | -1.48322E-22 | 0 | 0 |
| 12 | 0 | -2.14071E-09 | 1.47481E-14 | 1.28674E-18 | -8.43005E-23 | 0 | 0 |
| 13 | 0 | 4.39665E-09 | -4.42003E-14 | -1.81557E-18 | 1.48322E-22 | 0 | 0 |
| 33 | 0 | 2.90547E-08 | -1.69007E-13 | -3.34287E-18 | 4.20422E-22 | 0 | 0 |
| 43 | 0 | -8.316E-08 | 1.76877E-13 | 8.02277E-17 | -1.76968E-21 | 0 | 0 |
| 48 | 0 | 1.17497E-07 | -2.25496E-11 | 1.1164E-14 | -2.86686E-18 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.2 |  | 0.0008 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.75. The one at the object is
  calculated with the magnification.
- Misprint: one term of an aspheric surface is printed as -181557E-17. -.181557E-17 is used.
- Index: not printed. 1.559710 for calcium fluoride at 157.13 nm is used.
- Field: a slit of 22 x 7 mm, 4.62 mm off the axis at the image.
- Straight drawing: the folding mirrors stand at an angle in the patent. The table has them straight
  on one axis.
- With this correction the path difference on the axis at NA 0.75 is 0.049 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
