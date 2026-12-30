# Lithography lens with mirrors, 193 nm, NA 0.7, table 4

- lens: US6665126B2/embodiment-4
- source: US6665126B2
- example: Table 4, in text.md
- type: lithography, mirrors and lenses
- elements: 28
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
- Stop: surface 49.
- Numerical aperture at the object 0.175.
- Field: image heights up to 17.8.
- Image: surface 60, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 434.57513 | 22 | 1.560289 |  |
| 2 | sphere | 36267.41 | 82 | air |  |
| 3 | sphere | infinity | 477.044163 | air |  |
| 4 | sphere | infinity | 0 | air |  |
| 5 | sphere | -254.30195 | 16 | 1.560289 |  |
| 6 | sphere | -532.25303 | 29.144125 | air |  |
| 7 | sphere | -204.79768 | 16 | 1.560289 |  |
| 8 | sphere | -421.29373 | 13.323325 | air |  |
| 9 | sphere | infinity | 1e-05 | mirror | plane mirror |
| 10 | even asphere | 285.25831 | 13.323325 | mirror | mirror |
| 11 | sphere | 421.29373 | 16 | 1.560289 |  |
| 12 | sphere | 204.79768 | 29.144125 | air |  |
| 13 | sphere | 532.25303 | 16 | 1.560289 |  |
| 14 | sphere | 254.30195 | 537.666508 | air |  |
| 15 | sphere | infinity | 0 | air |  |
| 16 | sphere | infinity | 63.77886 | air |  |
| 17 | sphere | 801.47063 | 30.67531 | 1.560289 |  |
| 18 | sphere | -741.91592 | 0.1 | air |  |
| 19 | sphere | 852.20028 | 21.124661 | 1.560289 |  |
| 20 | sphere | -1040.4167 | 31.707289 | air |  |
| 21 | sphere | -270.54645 | 26.18759 | 1.560289 |  |
| 22 | sphere | 600.4825 | 18.319696 | air |  |
| 23 | sphere | 774.95053 | 41.436216 | 1.560289 |  |
| 24 | sphere | -355.71105 | 1 | air |  |
| 25 | sphere | 1591.83158 | 29.49029 | 1.560289 |  |
| 26 | sphere | -556.23481 | 53.458289 | air |  |
| 27 | sphere | 854.87463 | 16 | 1.560289 |  |
| 28 | sphere | 282.30181 | 54.422763 | air |  |
| 29 | sphere | -261.43332 | 24.488537 | 1.560289 |  |
| 30 | sphere | -411.65692 | 1 | air |  |
| 31 | sphere | 1107.48205 | 37.032421 | 1.560289 |  |
| 32 | sphere | -513.59706 | 246.56286 | air |  |
| 33 | sphere | 423.57328 | 28.982815 | 1.560289 |  |
| 34 | sphere | 76613.31446 | 1 | air |  |
| 35 | sphere | 237.50869 | 16 | 1.560289 |  |
| 36 | sphere | 171.60021 | 63.162192 | air |  |
| 37 | sphere | -285.36403 | 50 | 1.560289 |  |
| 38 | sphere | -902.91449 | 95.05031 | air |  |
| 39 | sphere | -733.54713 | 21.388284 | 1.560289 |  |
| 40 | sphere | -375.20521 | 1 | air |  |
| 41 | sphere | 436.34842 | 50 | 1.560289 |  |
| 42 | sphere | 264.04939 | 12 | air |  |
| 43 | sphere | 395.02148 | 37.208539 | 1.560289 |  |
| 44 | sphere | -792.61152 | 1 | air |  |
| 45 | sphere | 215.61815 | 20.499145 | 1.560289 |  |
| 46 | sphere | 165.98868 | 14.685149 | air |  |
| 47 | sphere | 248.36356 | 31 | 1.560289 |  |
| 48 | sphere | 3136.09812 | -8.174425 | air |  |
| 49 | sphere | infinity | 9.174425 | air | stop |
| 50 | sphere | 149.01853 | 41.33145 | 1.560289 |  |
| 51 | even asphere | 363.61783 | 14.435195 | air |  |
| 52 | sphere | 881.72413 | 29.308297 | 1.560289 |  |
| 53 | sphere | 121.03439 | 14.172084 | air |  |
| 54 | sphere | 207.6518 | 41.413236 | 1.560289 |  |
| 55 | sphere | -639.91052 | 0.1 | air |  |
| 56 | sphere | 123.89834 | 65 | 1.501436 |  |
| 57 | sphere | 609.59778 | 0.1 | air |  |
| 58 | sphere | 186.60911 | 35.73294 | 1.501436 |  |
| 59 | sphere | -313.58998 | 15.000087 | air |  |
| 60 | sphere | infinity |  |  | image |

The number in the material column is the index at 193.3 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 10 | 0 | 1.16419E-10 | 1.12957E-15 | -9.37828E-21 | -4.66752E-25 | 5.06427E-29 | -1.85566E-33 |
| 51 | 0 | 1.06229E-09 | -2.33769E-13 | -1.28409E-18 | -7.20355E-22 | 5.77731E-26 | -1.4782E-30 |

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
- With NA 0.7 the path difference on the axis is 0.033 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
