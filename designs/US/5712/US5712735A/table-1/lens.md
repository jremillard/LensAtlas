# Catadioptric lithography lens for 248 nm, 5 times smaller, NA 0.45

- lens: US5712735A/table-1
- source: US5712735A
- example: Table 1, FIG. 2, in text.md
- type: lithography, mirrors and lenses
- elements: 13
- surfaces: sphere, mirror
- materials: fused silica and calcium fluoride
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.45
- object_field_mm: 100
- wavelength_um: 0.248
- reading: AI

## Description

A reduction lens for the exposure machines that print computer chips, by Nikon, from the patent
"Catadioptric reduction projection optical system". Lenses, a beam splitter and a concave mirror:
the mirror does most of the focusing without color errors, and the light goes back through or off
the beam splitter to the last lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Materials are given by name. The index is that at 248 nm, the wavelength of the laser, as printed.

## System

- Object at a distance of 161.9 from surface 1.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Numerical aperture at the object 0.09.
- Field: image heights up to 10.
- Image: surface 27, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 473.382 | 23 | CaF2 | patent surface 2 |
| 2 | sphere | 171.144 | 6 | air | patent surface 3 |
| 3 | sphere | 172.453 | 29 | SiO2 | patent surface 4 |
| 4 | sphere | -246.006 | 16.818 | air | patent surface 5 |
| 5 | sphere | 148.803 | 20 | SiO2 | patent surface 6 |
| 6 | sphere | -2656.033 | 1 | air | patent surface 7 |
| 7 | sphere | 230.632 | 16 | CaF2 | patent surface 8 |
| 8 | sphere | 102.96 | 30 | air | patent surface 9 |
| 9 | sphere | -143.364 | 18 | SiO2 | patent surface 10 |
| 10 | sphere | 147.73 | 223.179 | air | patent surface 11 |
| 11 | sphere | infinity | 145 | SiO2 | patent surface 12 |
| 12 | sphere | infinity | 20 | air | patent surface 13 |
| 13 | sphere | -394.591 | -20 | mirror | concave mirror, patent surface 14 |
| 14 | sphere | infinity | -72.5 | SiO2 | patent surface 15 |
| 15 | sphere | infinity | 72.5 | mirror | flat mirror, drawn straight, patent surface 16 |
| 16 | sphere | infinity | 42.626 | air | patent surface 17 |
| 17 | sphere | 81.489 | 17 | CaF2 | patent surface 18 |
| 18 | sphere | -1339.728 | 7 | air | patent surface 19 |
| 19 | sphere | -172.194 | 11 | SiO2 | patent surface 20 |
| 20 | sphere | 204.909 | 4.3 | air | patent surface 21 |
| 21 | sphere | 461.579 | 23.8 | CaF2 | patent surface 22 |
| 22 | sphere | -142.095 | 0.2 | air | patent surface 23 |
| 23 | sphere | 55.322 | 18.273 | SiO2 | patent surface 24 |
| 24 | sphere | 40.925 | 3 | air | patent surface 25 |
| 25 | sphere | 53.59 | 11 | CaF2 | patent surface 26 |
| 26 | sphere | 849.726 | 17.541 | air | patent surface 27 |
| 27 | sphere | infinity |  |  | image |

Index at 248 nm, as printed: SiO2 (fused silica) 1.50855, CaF2 (calcium fluoride) 1.46799. A mirror
sends the light back into the material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.2 |  | 0.0008 | printed | text |
| bf | paraxial image from the last surface of the table |  | 17.541 | mm | 0.02 | printed | the last distance of the table |
| na_image | numerical aperture at the image | axis | 0.45 |  | 0.0045 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light on the axis meets within less than 0.1 waves at the best focus, so the whole table is
  right.
- Stop: the text does not name one. The concave mirror, surface 13, is a natural place, because the
  light is almost parallel in front of it.
- Field: the patent gives a circle of 20 mm diameter on the wafer.
- A half-transparent mirror sends the light to the side. The table is drawn straight, without the
  angles. The patent turns the sign of the distances at each reflection, and so does this file.
- A thin quarter-wave plate is left out in the patent too.
- The table was read by an AI from the text of the patent and traced before it was taken.
