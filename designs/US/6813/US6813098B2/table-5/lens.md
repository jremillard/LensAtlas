# Dyson lithography lens, same size, NA 0.34 to 0.16

- lens: US6813098B2/table-5
- source: US6813098B2
- example: Table 5, in text.md
- type: lithography, mirrors and lenses
- elements: 5
- surfaces: sphere, even asphere, mirror
- materials: BAL35Y, BSL7Y, PBM8Y, fused silica, one index each
- configurations: 1
- object: finite
- magnification: -1.0
- numerical_aperture: 0.34
- wavelength_um: 0.365015
- reading: AI

## Description

A lens by Ultratech that makes an image of the same size on large wafers, for chip packages and
bumps. The light goes twice through a prism and three lenses and is sent back by one concave mirror.
3 of the surfaces are aspheric. A stop of variable size at the mirror trades sharpness of detail for
a larger field and more depth. It works with several lines of a mercury lamp at once.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 365.015 nm, the i line of mercury: BAL35Y 1.612606, BSL7Y 1.535739, PBM8Y 1.636037,
  SiO2 1.474539.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 4 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.34.
- Field: object heights up to 66.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 80 | BAL35Y |  |
| 2 | sphere | infinity | 60 | BSL7Y |  |
| 3 | even asphere | -169 | 1 | air |  |
| 4 | even asphere | -168.308 | 159 | PBM8Y |  |
| 5 | sphere | -328.667 | 85 | SiO2 |  |
| 6 | sphere | -369.295 | 811.001 | air |  |
| 7 | even asphere | -1205.019 | -811.001 | mirror | concave mirror, stop |
| 8 | sphere | -369.295 | -85 | SiO2 |  |
| 9 | sphere | -328.667 | -159 | PBM8Y |  |
| 10 | even asphere | -168.308 | -1 | air |  |
| 11 | even asphere | -169 | -60 | BSL7Y |  |
| 12 | sphere | infinity | -80 | BAL35Y |  |
| 13 | sphere | infinity | -4 | air |  |
| 14 | sphere | infinity |  |  | image |

BAL35Y has the index 1.612606; BSL7Y has the index 1.535739; PBM8Y has the index 1.636037; SiO2 has
the index 1.474539. SiO2 is fused silica. A mirror sends the light back into the material in front
of it.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 5.46967E-09 | -8.10529E-13 | 1.87242E-17 | -1.05341E-22 | 9.94673E-27 |
| 4 | 0 | 4.20887E-09 | -6.82822E-13 | 1.52374E-17 | -8.77226E-23 | 7.18721E-27 |
| 7 | 0 | 3.8396E-14 | 3.24431E-19 | 2.56074E-24 | -3.42429E-30 | 0 |
| 10 | 0 | 4.20887E-09 | -6.82822E-13 | 1.52374E-17 | -8.77226E-23 | 7.18721E-27 |
| 11 | 0 | 5.46967E-09 | -8.10529E-13 | 1.87242E-17 | -1.05341E-22 | 9.94673E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 1 |  | 0.004 | printed | text |
| na_image | numerical aperture at the image | axis | 0.34 |  | 0.0034 | printed | table header |
| image | paraxial image behind the last surface of the table |  | -4.0 | mm | 0.01 | printed | working distance of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the glasses and prints no index. The numbers follow from the dispersion formulas
  of the maker Ohara, and of Malitson for quartz glass. At 375 nm: BAL35Y 1.610522, BSL7Y 1.534026,
  PBM8Y 1.632071, SiO2 1.473141; at 360 nm: BAL35Y 1.613727, BSL7Y 1.536660, PBM8Y 1.638208, SiO2
  1.475289.
- The lens is made for the lines at 375 nm, 365 nm, 360 nm together. With all of 360, 365 and 375 nm
  the light on the axis meets in one point, with path differences below 0.05 waves at the full
  aperture.
- A Dyson lens: the light goes through the lenses to the mirror and back through the same lenses.
  The image lies in the plane of the object, on the other side of the axis. Two prisms turn the
  light aside there; the table is drawn straight, with the prisms as a plate.
- The table prints each surface once. The way back is added here.
- The numerical aperture can be changed with the stop at the mirror, from 0.16 to 0.34. The field
  height is 66 mm at the largest aperture and 81 mm at the smallest.
- The table was read by an AI from the text of the patent and traced before it was taken.
