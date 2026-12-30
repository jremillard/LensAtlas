# Lithography system of six mirrors, 13.4 nm, NA 0.25, embodiment 1

- lens: US6188513B1/embodiment-1
- source: US6188513B1
- example: Table 1.0, in text.md
- type: lithography, mirrors
- elements: 6
- surfaces: sphere, even asphere, mirror
- materials: mirrors only
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.25
- wavelength_um: 0.0134
- reading: AI

## Description

A reduction system of six aspheric mirrors for extreme ultraviolet light of 13.4 nm, by Hudyma and
Shafer, from the patent "High numerical aperture ring field projection system for extreme
ultraviolet lithography". Only a narrow ring around the axis is used.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Only mirrors, so no index is needed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 571.360799 from surface 1.
- Stop: surface 2.
- Numerical aperture at the object 0.0625.
- Field: object heights up to 124.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 2075.00938 | -388.171957 | mirror | mirror |
| 2 | even asphere | 675.69513 | 388.271957 | mirror | mirror, stop |
| 3 | even asphere | 285.88109 | -353.558017 | mirror | mirror |
| 4 | even asphere | 635.18525 | 933.029984 | mirror | mirror |
| 5 | even asphere | 851.89756 | -365.631792 | mirror | mirror |
| 6 | even asphere | 466.29182 | 395.631792 | mirror | mirror |
| 7 | sphere | infinity |  |  | image |

All surfaces are mirrors.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.57792E-10 | 3.3782E-15 | 1.92267E-20 | 1.3845E-23 | -1.30398E-27 | 0 | 0 | 0 |
| 2 | 0 | -1.2058E-10 | -3.48526E-15 | -7.27992E-20 | -1.09166E-24 | 1.02773E-29 | 0 | 0 | 0 |
| 3 | 0 | -2.52549E-12 | 4.59863E-14 | -4.08832E-18 | 7.35791E-22 | -6.10556E-26 | 0 | 0 | 0 |
| 4 | 0 | -2.54088E-11 | 1.074E-16 | -3.68172E-21 | 4.78919E-26 | -2.69303E-31 | 0 | 0 | 0 |
| 5 | 0 | 7.80133E-09 | 3.4276E-14 | -2.19165E-18 | -3.56267E-22 | 3.27541E-26 | 0 | 0 | 0 |
| 6 | 0 | 1.66825E-10 | 1.26597E-15 | 8.21011E-21 | 1.09536E-25 | -7.00172E-31 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | object heights 116 to 124 | 0.25 |  | 0.004 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.25. The one at the object is
  calculated with the magnification.
- Field: a narrow arc between the object heights 116 and 124.
- Stop: the text puts it on the second mirror.
- Real rays from the object heights 116 to 124 through the stop meet within 0.13 micrometer at the
  printed image plane, and the magnification there is 0.2500, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
