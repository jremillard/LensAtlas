# Lithography system of six mirrors, 13.4 nm, NA 0.25, embodiment 2

- lens: US6188513B1/embodiment-2
- source: US6188513B1
- example: Table 4.0, in text.md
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

- Object at a distance of 567.467393 from surface 1.
- Stop: surface 2.
- Numerical aperture at the object 0.0625.
- Field: object heights up to 124.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 2493.25111 | -453.261681 | mirror | mirror |
| 2 | even asphere | 880.12446 | 659.851188 | mirror | mirror, stop |
| 3 | even asphere | 395.90747 | -240.149104 | mirror | mirror |
| 4 | even asphere | 549.77133 | 810.834096 | mirror | mirror |
| 5 | even asphere | 540.89114 | -437.923482 | mirror | mirror |
| 6 | even asphere | 536.4053 | 481.514945 | mirror | mirror |
| 7 | sphere | infinity |  |  | image |

All surfaces are mirrors.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 108.912559 | 0 | -1.69344E-14 | 1.82749E-19 | -2.93896E-24 | -4.39041E-28 | 0 | 0 | 0 |
| 2 | -0.359058 | 0 | -1.2545E-15 | -1.72336E-20 | -9.5217E-25 | 1.51236E-29 | 0 | 0 | 0 |
| 3 | 0.353432 | 0 | 8.01144E-16 | 1.61174E-18 | -1.4607E-22 | 4.83801E-27 | 0 | 0 | 0 |
| 4 | 0.044131 | 0 | -3.96133E-16 | 1.338E-20 | -1.68119E-25 | 7.88048E-31 | 0 | 0 | 0 |
| 5 | 8.409102 | 0 | -1.13242E-14 | -6.54658E-18 | 4.14867E-22 | -4.89932E-26 | 0 | 0 | 0 |
| 6 | 0.087959 | 0 | 9.19401E-17 | 9.59686E-22 | -6.71232E-27 | 2.73731E-31 | 0 | 0 | 0 |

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
- Real rays from the object heights 116 to 124 through the stop meet within 0.044 micrometer at the
  printed image plane, and the magnification there is 0.2500, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
