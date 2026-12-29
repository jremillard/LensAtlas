# Catadioptric lithography lens for 248 nm, 5 times smaller, NA 0.45

- lens: US5251070A/table-3
- source: US5251070A
- example: Table 3, FIG. 6, in text.md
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

- Object at a distance of 85.91 from surface 1.
- Stop: not given in the text. Use surface 17. No expected value depends on it.
- Numerical aperture at the object 0.09.
- Field: image heights up to 10.
- Image: surface 31, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -694.027 | 23 | SiO2 | patent surface 2 |
| 2 | sphere | 184.154 | 7 | air | patent surface 3 |
| 3 | sphere | 200.697 | 29 | CaF2 | patent surface 4 |
| 4 | sphere | -164.649 | 170.247 | air | patent surface 5 |
| 5 | sphere | -613.671 | 16 | CaF2 | patent surface 6 |
| 6 | sphere | 177.239 | 33 | air | patent surface 7 |
| 7 | sphere | -91.491 | 28 | CaF2 | patent surface 8 |
| 8 | sphere | -104.633 | 154.707 | air | patent surface 9 |
| 9 | sphere | 852.687 | 30 | SiO2 | patent surface 10 |
| 10 | sphere | -282.186 | 80 | air | patent surface 11 |
| 11 | sphere | infinity | 20 | SiO2 | patent surface 12 |
| 12 | sphere | infinity | 125 | air | patent surface 13 |
| 13 | sphere | infinity | 20 | SiO2 | patent surface 14 |
| 14 | sphere | infinity | 86 | air | patent surface 15 |
| 15 | sphere | -219.923 | 20 | SiO2 | patent surface 16 |
| 16 | sphere | -706.69 | 5 | air | patent surface 17 |
| 17 | sphere | -377.539 | -5 | mirror | concave mirror, patent surface 18 |
| 18 | sphere | -706.69 | -20 | SiO2 | patent surface 19 |
| 19 | sphere | -219.923 | -86 | air | patent surface 20 |
| 20 | sphere | infinity | 80.126 | mirror | flat mirror, drawn straight, patent surface 21 |
| 21 | sphere | 81.237 | 17 | CaF2 | patent surface 22 |
| 22 | sphere | -4495.256 | 4 | air | patent surface 23 |
| 23 | sphere | -168.107 | 12 | SiO2 | patent surface 24 |
| 24 | sphere | 511.018 | 5 | air | patent surface 25 |
| 25 | sphere | -2867.36 | 14 | CaF2 | patent surface 26 |
| 26 | sphere | -147.91 | 1.3 | air | patent surface 27 |
| 27 | sphere | 45.917 | 24.096 | SiO2 | patent surface 28 |
| 28 | sphere | 30.175 | 3 | air | patent surface 29 |
| 29 | sphere | 36.392 | 18 | CaF2 | patent surface 30 |
| 30 | sphere | 369.346 | 14.381 | air | patent surface 31 |
| 31 | sphere | infinity |  |  | image |

Index at 248 nm, as printed: SiO2 (fused silica) 1.50855, CaF2 (calcium fluoride) 1.46799. A mirror
sends the light back into the material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.2 |  | 0.0008 | printed | text |
| bf | paraxial image from the last surface of the table |  | 14.381 | mm | 0.02 | printed | the last distance of the table |
| na_image | numerical aperture at the image | axis | 0.45 |  | 0.0045 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light on the axis meets within less than 0.1 waves at the best focus, so the whole table is
  right.
- Stop: the text does not name one. The concave mirror, surface 17, is a natural place, because the
  light is almost parallel in front of it.
- Field: the patent gives a circle of 20 mm diameter on the wafer.
- A half-transparent mirror sends the light to the side. The table is drawn straight, without the
  angles. The patent turns the sign of the distances at each reflection, and so does this file.
- A thin quarter-wave plate is left out in the patent too.
- The table was read by an AI from the text of the patent and traced before it was taken.
