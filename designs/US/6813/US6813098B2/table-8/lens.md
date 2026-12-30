# Dyson lithography lens, same size, NA 0.365 to 0.16

- lens: US6813098B2/table-8
- source: US6813098B2
- example: Table 8, in text.md
- type: lithography, mirrors and lenses
- elements: 5
- surfaces: sphere, even asphere, mirror
- materials: BSM51Y, PBL25Y, PBL6Y, fused silica, one index each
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
- The index at 365.015 nm, the i line of mercury: BSM51Y 1.627426, PBL25Y 1.619284, PBL6Y 1.559593,
  SiO2 1.474539.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 11.3509 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.365.
- Field: object heights up to 57.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 80 | BSM51Y |  |
| 2 | sphere | infinity | 51 | SiO2 |  |
| 3 | sphere | -175.21 | 23 | PBL25Y |  |
| 4 | even asphere | -294.442 | 6.8644 | air |  |
| 5 | even asphere | -289.633 | 163 | PBL6Y |  |
| 6 | sphere | -321.517 | 864.7848 | air |  |
| 7 | even asphere | -1203.387 | -864.7848 | mirror | concave mirror, stop |
| 8 | sphere | -321.517 | -163 | PBL6Y |  |
| 9 | even asphere | -289.633 | -6.8644 | air |  |
| 10 | even asphere | -294.442 | -23 | PBL25Y |  |
| 11 | sphere | -175.21 | -51 | SiO2 |  |
| 12 | sphere | infinity | -80 | BSM51Y |  |
| 13 | sphere | infinity | -11.3509 | air |  |
| 14 | sphere | infinity |  |  | image |

BSM51Y has the index 1.627426; PBL25Y has the index 1.619284; PBL6Y has the index 1.559593; SiO2 has
the index 1.474539. SiO2 is fused silica. A mirror sends the light back into the material in front
of it.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 3.29229E-09 | 4.47452E-14 | 2.30196E-18 | -1.82555E-23 | 3.71228E-27 |
| 5 | 0 | 2.56224E-09 | 3.75856E-14 | 2.25175E-18 | -2.22294E-23 | 3.60983E-27 |
| 7 | 0 | 1.58199E-13 | 9.40171E-19 | 2.63048E-24 | 0 | 0 |
| 9 | 0 | 2.56224E-09 | 3.75856E-14 | 2.25175E-18 | -2.22294E-23 | 3.60983E-27 |
| 10 | 0 | 3.29229E-09 | 4.47452E-14 | 2.30196E-18 | -1.82555E-23 | 3.71228E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 1 |  | 0.004 | printed | text |
| na_image | numerical aperture at the image | axis | 0.365 |  | 0.00365 | printed | table header |
| image | paraxial image behind the last surface of the table |  | -11.3509 | mm | 0.01 | printed | working distance of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the glasses and prints no index. The numbers follow from the dispersion formulas
  of the maker Ohara, and of Malitson for quartz glass. At 375 nm: BSM51Y 1.625264, PBL25Y 1.615607,
  PBL6Y 1.556976, SiO2 1.473141; at 360 nm: BSM51Y 1.628589, PBL25Y 1.621292, PBL6Y 1.561015, SiO2
  1.475289.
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
