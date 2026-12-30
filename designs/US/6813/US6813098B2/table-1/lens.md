# Dyson lithography lens, same size, NA 0.34 to 0.16

- lens: US6813098B2/table-1
- source: US6813098B2
- example: Table 1, in text.md
- type: lithography, mirrors and lenses
- elements: 4
- surfaces: sphere, even asphere, mirror
- materials: BSM51Y, PBL1Y, fused silica, one index each
- configurations: 1
- object: finite
- magnification: -1.0
- numerical_aperture: 0.34
- wavelength_um: 0.365015
- reading: AI

## Description

A lens by Ultratech that makes an image of the same size on large wafers, for chip packages and
bumps. The light goes twice through a prism and two lenses and is sent back by one concave mirror. 3
of the surfaces are aspheric. A stop of variable size at the mirror trades sharpness of detail for a
larger field and more depth. It works with several lines of a mercury lamp at once.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 365.015 nm, the i line of mercury: BSM51Y 1.627426, PBL1Y 1.579306, SiO2 1.474539.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 5.304 from surface 1.
- Stop: surface 6.
- Numerical aperture at the object 0.34.
- Field: object heights up to 66.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 80 | BSM51Y |  |
| 2 | sphere | infinity | 68 | SiO2 |  |
| 3 | even asphere | -150.394 | 1 | air |  |
| 4 | sphere | -150.417 | 184.8479 | PBL1Y |  |
| 5 | even asphere | -324.61 | 860.8484 | air |  |
| 6 | even asphere | -1200.444 | -860.8484 | mirror | concave mirror, stop |
| 7 | even asphere | -324.61 | -184.8479 | PBL1Y |  |
| 8 | sphere | -150.417 | -1 | air |  |
| 9 | even asphere | -150.394 | -68 | SiO2 |  |
| 10 | sphere | infinity | -80 | BSM51Y |  |
| 11 | sphere | infinity | -5.304 | air |  |
| 12 | sphere | infinity |  |  | image |

BSM51Y has the index 1.627426; PBL1Y has the index 1.579306; SiO2 has the index 1.474539. SiO2 is
fused silica. A mirror sends the light back into the material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 4.59626E-10 | -8.87321E-15 | 2.79771E-20 | 7.00047E-23 | -7.87543E-27 |
| 5 | 0 | -3.68142E-11 | 1.06325E-15 | -6.0262E-20 | 2.04254E-24 | -2.37962E-29 |
| 6 | 0 | -2.91291E-13 | 1.45193E-19 | -6.47718E-24 | 4.88039E-29 | 0 |
| 7 | 0 | -3.68142E-11 | 1.06325E-15 | -6.0262E-20 | 2.04254E-24 | -2.37962E-29 |
| 9 | 0 | 4.59626E-10 | -8.87321E-15 | 2.79771E-20 | 7.00047E-23 | -7.87543E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 1 |  | 0.004 | printed | text |
| na_image | numerical aperture at the image | axis | 0.34 |  | 0.0034 | printed | table header |
| image | paraxial image behind the last surface of the table |  | -5.304 | mm | 0.01 | printed | working distance of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the glasses and prints no index. The numbers follow from the dispersion formulas
  of the maker Ohara, and of Malitson for quartz glass. At 375 nm: BSM51Y 1.625264, PBL1Y 1.576342,
  SiO2 1.473141; at 360 nm: BSM51Y 1.628589, PBL1Y 1.580920, SiO2 1.475289.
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
