# Lithography lens with mirrors, 193 nm, NA 0.7, table 3

- lens: US6665126B2/embodiment-3
- source: US6665126B2
- example: Table 3, in text.md
- type: lithography, mirrors and lenses
- elements: 29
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
- Image: surface 62, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 412.00283 | 21 | 1.560289 |  |
| 2 | sphere | 13807.40229 | 82 | air |  |
| 3 | sphere | infinity | 473.169978 | air |  |
| 4 | sphere | infinity | 0 | air |  |
| 5 | sphere | -253.51555 | 16 | 1.560289 |  |
| 6 | sphere | -544.16517 | 27.805541 | air |  |
| 7 | sphere | -205.78974 | 16 | 1.560289 |  |
| 8 | sphere | -424.01744 | 13.131367 | air |  |
| 9 | sphere | infinity | 1e-05 | mirror | plane mirror |
| 10 | even asphere | 282.11038 | 13.131367 | mirror | mirror |
| 11 | sphere | 424.01744 | 16 | 1.560289 |  |
| 12 | sphere | 205.78974 | 27.805541 | air |  |
| 13 | sphere | 544.16517 | 16 | 1.560289 |  |
| 14 | sphere | 253.51555 | 530.616842 | air |  |
| 15 | sphere | infinity | 0 | air |  |
| 16 | sphere | infinity | 63.77886 | air |  |
| 17 | sphere | 636.23394 | 27.336162 | 1.560289 |  |
| 18 | sphere | -774.44237 | 0.1 | air |  |
| 19 | sphere | 638.45165 | 27.867198 | 1.560289 |  |
| 20 | sphere | -950.1095 | 26.66851 | air |  |
| 21 | sphere | -332.85587 | 38.386102 | 1.560289 |  |
| 22 | sphere | 866.08021 | 18.442845 | air |  |
| 23 | sphere | -1525.57443 | 47.039609 | 1.560289 |  |
| 24 | sphere | -390.53318 | 1 | air |  |
| 25 | sphere | 1733.78965 | 28.403565 | 1.560289 |  |
| 26 | sphere | -524.35781 | 0.1 | air |  |
| 27 | sphere | 835.74339 | 16 | 1.560289 |  |
| 28 | sphere | 298.64601 | 57.5 | air |  |
| 29 | sphere | -259.59279 | 16 | 1.560289 |  |
| 30 | sphere | -411.70682 | 1 | air |  |
| 31 | sphere | 1128.90538 | 36.253267 | 1.560289 |  |
| 32 | sphere | -477.96774 | 253.556594 | air |  |
| 33 | sphere | 435.03169 | 32.866003 | 1.560289 |  |
| 34 | sphere | -2559.4243 | 1 | air |  |
| 35 | sphere | 275.15076 | 16 | 1.560289 |  |
| 36 | sphere | 187.82645 | 66 | air |  |
| 37 | sphere | -296.62496 | 44.201058 | 1.560289 |  |
| 38 | sphere | -690.6272 | 135.986515 | air |  |
| 39 | sphere | 4019.70777 | 21.709054 | 1.560289 |  |
| 40 | sphere | -800.9071 | 1 | air |  |
| 41 | sphere | 853.98857 | 50 | 1.560289 |  |
| 42 | sphere | 254.20904 | 12.39991 | air |  |
| 43 | sphere | 408.20829 | 38.016254 | 1.560289 |  |
| 44 | sphere | -643.03332 | 1 | air |  |
| 45 | sphere | 228.71372 | 16 | 1.560289 |  |
| 46 | sphere | 175.28033 | 14.986197 | air |  |
| 47 | sphere | 269.82502 | 31.5 | 1.560289 |  |
| 48 | sphere | 20733.22818 | -7.061102 | air |  |
| 49 | sphere | infinity | 8.061102 | air | stop |
| 50 | sphere | 160.50399 | 37.926522 | 1.560289 |  |
| 51 | sphere | 457.13661 | 12.706908 | air |  |
| 52 | sphere | 1597.64988 | 23.273549 | 1.560289 |  |
| 53 | sphere | -728.49646 | 0.1 | air |  |
| 54 | sphere | -2709.38689 | 37.761809 | 1.560289 |  |
| 55 | sphere | 120.00817 | 10.277526 | air |  |
| 56 | sphere | 171.38842 | 38.22063 | 1.560289 |  |
| 57 | sphere | -2029.55473 | 0.1 | air |  |
| 58 | sphere | 116.83775 | 64.846281 | 1.501436 |  |
| 59 | sphere | 1815.17026 | 0.1 | air |  |
| 60 | sphere | 212.1591 | 28.928425 | 1.501436 |  |
| 61 | sphere | -501.97805 | 15.000534 | air |  |
| 62 | sphere | infinity |  |  | image |

The number in the material column is the index at 193.3 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 10 | 0 | 1.02286E-10 | 1.63583E-15 | 2.22395E-20 | -1.27469E-24 | 1.30171E-28 | -3.88631E-33 |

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
- With NA 0.7 the path difference on the axis is 0.055 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
