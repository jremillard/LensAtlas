# Dyson lithography lens, same size, NA 0.365 to 0.16

- lens: US6813098B2/table-9
- source: US6813098B2
- example: Table 9, in text.md
- type: lithography, mirrors and lenses
- elements: 5
- surfaces: sphere, even asphere, mirror
- materials: BSL7Y, BSM51Y, PBL6Y, PBM8Y, one index each
- configurations: 1
- object: finite
- magnification: -1.0
- numerical_aperture: 0.365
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
- The index at 365.015 nm, the i line of mercury: BSL7Y 1.535739, BSM51Y 1.627426, PBL6Y 1.559593,
  PBM8Y 1.636037.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 11.5085 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.365.
- Field: object heights up to 57.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 80 | BSM51Y |  |
| 2 | sphere | infinity | 47 | BSL7Y |  |
| 3 | sphere | -174.629 | 41.369 | PBM8Y |  |
| 4 | even asphere | -335.714 | 4.8062 | air |  |
| 5 | even asphere | -321.463 | 186.1886 | PBL6Y |  |
| 6 | sphere | -353.645 | 829.1278 | air |  |
| 7 | even asphere | -1206.872 | -829.1278 | mirror | concave mirror, stop |
| 8 | sphere | -353.645 | -186.1886 | PBL6Y |  |
| 9 | even asphere | -321.463 | -4.8062 | air |  |
| 10 | even asphere | -335.714 | -41.369 | PBM8Y |  |
| 11 | sphere | -174.629 | -47 | BSL7Y |  |
| 12 | sphere | infinity | -80 | BSM51Y |  |
| 13 | sphere | infinity | -11.5085 | air |  |
| 14 | sphere | infinity |  |  | image |

BSL7Y has the index 1.535739; BSM51Y has the index 1.627426; PBL6Y has the index 1.559593; PBM8Y has
the index 1.636037. SiO2 is fused silica. A mirror sends the light back into the material in front
of it.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 3.47004E-09 | 7.72901E-14 | 1.6275E-18 | 9.06117E-23 | 2.40527E-27 |
| 5 | 0 | 2.97392E-09 | 7.94839E-14 | 1.77849E-18 | 9.53056E-23 | 2.75133E-27 |
| 7 | 0 | 6.65017E-13 | 1.71571E-18 | 3.99957E-24 | 0 | 0 |
| 9 | 0 | 2.97392E-09 | 7.94839E-14 | 1.77849E-18 | 9.53056E-23 | 2.75133E-27 |
| 10 | 0 | 3.47004E-09 | 7.72901E-14 | 1.6275E-18 | 9.06117E-23 | 2.40527E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 1 |  | 0.004 | printed | text |
| na_image | numerical aperture at the image | axis | 0.365 |  | 0.00365 | printed | table header |
| image | paraxial image behind the last surface of the table |  | -11.5085 | mm | 0.01 | printed | working distance of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the glasses and prints no index. The numbers follow from the dispersion formulas
  of the maker Ohara, and of Malitson for quartz glass. At 375 nm: BSL7Y 1.534026, BSM51Y 1.625264,
  PBL6Y 1.556976, PBM8Y 1.632071; at 360 nm: BSL7Y 1.536660, BSM51Y 1.628589, PBL6Y 1.561015, PBM8Y
  1.638208.
- The lens is made for the lines at 375 nm, 365 nm, 360 nm together. With all of 360, 365 and 375 nm
  the light on the axis meets in one point, with path differences below 0.05 waves at the full
  aperture.
- A Dyson lens: the light goes through the lenses to the mirror and back through the same lenses.
  The image lies in the plane of the object, on the other side of the axis. Two prisms turn the
  light aside there; the table is drawn straight, with the prisms as a plate.
- The table prints each surface once. The way back is added here.
- The numerical aperture can be changed with the stop at the mirror, from 0.16 to 0.365. The field
  height is 57 mm at the largest aperture and 81 mm at the smallest.
- The table was read by an AI from the text of the patent and traced before it was taken.
