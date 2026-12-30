# Dyson lithography lens, same size, NA 0.16, field height 80 mm

- lens: US6879383B2/table-3
- source: US6879383B2
- example: Table 3, in text.md
- type: lithography, mirrors and lenses
- elements: 6
- surfaces: sphere, even asphere, mirror
- materials: BSM51Y, fused silica, PBL25Y, PBL6Y, one index each
- configurations: 1
- object: finite
- magnification: -1.0
- numerical_aperture: 0.16
- wavelength_um: 0.404656
- reading: AI

## Description

A lens by Ultratech that makes an image of the same size, for large chips and packages. The light
goes twice through a prism and three lenses and is sent back by one concave mirror. One lens surface
is aspheric. It works with several lines of a mercury lamp at once.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 404.656 nm, the wavelength of the patent: BSM51Y 1.619849, SiO2 1.469617, PBL25Y
  1.606703 and PBL6Y 1.550556.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10.8465 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.16.
- Field: object heights up to 80.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 80 | BSM51Y |  |
| 2 | sphere | infinity | 72.5 | SiO2 |  |
| 3 | sphere | -162.62 | 58 | PBL25Y |  |
| 4 | even asphere | -256.821 | 3 | air |  |
| 5 | sphere | -243.113 | 99 | PBL6Y |  |
| 6 | sphere | -293.337 | 826.654 | air |  |
| 7 | sphere | -1155.917 | -826.654 | mirror | concave mirror, stop |
| 8 | sphere | -293.337 | -99 | PBL6Y |  |
| 9 | sphere | -243.113 | -3 | air |  |
| 10 | even asphere | -256.821 | -58 | PBL25Y |  |
| 11 | sphere | -162.62 | -72.5 | SiO2 |  |
| 12 | sphere | infinity | -80 | BSM51Y |  |
| 13 | sphere | infinity | -10.8465 | air |  |
| 14 | sphere | infinity |  |  | image |

BSM51Y has the index 1.619849; SiO2 is fused silica with the index 1.469617; PBL25Y has the index
1.606703; PBL6Y has the index 1.550556. A mirror sends the light back into the material in front of
it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 3.75598E-10 | 4.73168E-16 | 3.85739E-19 | -5.12132E-24 |
| 10 | 0 | 3.75598E-10 | 4.73168E-16 | 3.85739E-19 | -5.12132E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 1 |  | 0.004 | printed | text |
| na_image | numerical aperture at the image | axis | 0.16 |  | 0.0016 | printed | text |
| image | paraxial image behind the last surface of the table |  | -10.8465 | mm | 0.01 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the table names the mirror.
- The lens is made for several lines of the mercury lamp together: 460 nm, 436 nm, 405 nm, 365 nm,
  360 nm. The table is checked at all of 365, 405 and 436 nm: the image moves by less than 0.01 mm.
- The patent names the glasses and prints no index. The numbers follow from the dispersion formulas
  of the maker Ohara for BSM51Y, PBL25Y and PBL6Y, and of Malitson for quartz glass. At 365 nm:
  BSM51Y 1.627426, SiO2 1.474539, PBL25Y 1.619284, PBL6Y 1.559593; at 436 nm: BSM51Y 1.615395, SiO2
  1.466693, PBL25Y 1.599665, PBL6Y 1.545403.
- A Dyson lens: the light goes through the lenses to the mirror and back through the same lenses.
  The image lies in the plane of the object, on the other side of the axis. Two prisms turn the
  light aside there; the table is drawn straight, with the prisms as a plate.
- The table prints each surface once. The way back is added here.
- Aperture: the numerical aperture 0.16 at the image is printed. The one at the object is this times
  the magnification.
- Field: the table gives this field height.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
