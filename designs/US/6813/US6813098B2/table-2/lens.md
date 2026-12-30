# Dyson lithography lens, same size, NA 0.26 to 0.16

- lens: US6813098B2/table-2
- source: US6813098B2
- example: Table 2, in text.md
- type: lithography, mirrors and lenses
- elements: 4
- surfaces: sphere, even asphere, mirror
- materials: BSM51Y, PBL1Y, fused silica, one index each
- configurations: 1
- object: finite
- magnification: -1.0
- numerical_aperture: 0.26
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

- Object at a distance of 4.1391 from surface 1.
- Stop: surface 6.
- Numerical aperture at the object 0.26.
- Field: object heights up to 82.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 80 | BSM51Y |  |
| 2 | sphere | infinity | 81 | SiO2 |  |
| 3 | even asphere | -157.59 | 1 | air |  |
| 4 | sphere | -157.192 | 179.5 | PBL1Y |  |
| 5 | even asphere | -327.055 | 854.3609 | air |  |
| 6 | even asphere | -1201.392 | -854.3609 | mirror | concave mirror, stop |
| 7 | even asphere | -327.055 | -179.5 | PBL1Y |  |
| 8 | sphere | -157.192 | -1 | air |  |
| 9 | even asphere | -157.59 | -81 | SiO2 |  |
| 10 | sphere | infinity | -80 | BSM51Y |  |
| 11 | sphere | infinity | -4.1391 | air |  |
| 12 | sphere | infinity |  |  | image |

BSM51Y has the index 1.627426; PBL1Y has the index 1.579306; SiO2 has the index 1.474539. SiO2 is
fused silica. A mirror sends the light back into the material in front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.60684E-10 | -1.35154E-14 | 5.07503E-19 | -6.06762E-23 |
| 5 | 0 | -1.89903E-11 | 7.27523E-16 | -2.41462E-21 | -7.65323E-26 |
| 6 | 0 | -5.58053E-13 | -7.98974E-19 | 1.54865E-23 | -1.37639E-28 |
| 7 | 0 | -1.89903E-11 | 7.27523E-16 | -2.41462E-21 | -7.65323E-26 |
| 9 | 0 | 3.60684E-10 | -1.35154E-14 | 5.07503E-19 | -6.06762E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 1 |  | 0.004 | printed | text |
| na_image | numerical aperture at the image | axis | 0.26 |  | 0.0026 | printed | table header |
| image | paraxial image behind the last surface of the table |  | -4.1391 | mm | 0.01 | printed | working distance of the table |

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
- The numerical aperture can be changed with the stop at the mirror, from 0.16 to 0.26. The table
  gives one field height, 82 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
