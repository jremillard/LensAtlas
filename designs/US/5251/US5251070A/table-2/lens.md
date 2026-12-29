# Catadioptric lithography lens for 248 nm, 5 times smaller, NA 0.4

- lens: US5251070A/table-2
- source: US5251070A
- example: Table 2, FIG. 5, in text.md
- type: lithography, mirrors and lenses
- elements: 14
- surfaces: sphere, mirror
- materials: fused silica and calcium fluoride
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.4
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

- Object at a distance of 71.91 from surface 1.
- Stop: not given in the text. Use surface 21. No expected value depends on it.
- Numerical aperture at the object 0.08.
- Field: image heights up to 10.
- Image: surface 37, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -331.269 | 20 | CaF2 | patent surface 2 |
| 2 | sphere | 247.759 | 4 | air | patent surface 3 |
| 3 | sphere | 242.788 | 32 | SiO2 | patent surface 4 |
| 4 | sphere | -149.834 | 16.818 | air | patent surface 5 |
| 5 | sphere | 381.244 | 20 | SiO2 | patent surface 6 |
| 6 | sphere | -251.08 | 1 | air | patent surface 7 |
| 7 | sphere | 181.255 | 16 | CaF2 | patent surface 8 |
| 8 | sphere | 111.725 | 30 | air | patent surface 9 |
| 9 | sphere | -116.618 | 18 | SiO2 | patent surface 10 |
| 10 | sphere | 374.749 | 50 | air | patent surface 11 |
| 11 | sphere | infinity | 20 | SiO2 | patent surface 12 |
| 12 | sphere | infinity | 70 | air | patent surface 13 |
| 13 | sphere | infinity | 20 | SiO2 | patent surface 14 |
| 14 | sphere | infinity | 90 | air | patent surface 15 |
| 15 | sphere | infinity | 20 | SiO2 | patent surface 16 |
| 16 | sphere | infinity | 94 | air | patent surface 17 |
| 17 | sphere | infinity | 20 | SiO2 | patent surface 18 |
| 18 | sphere | infinity | 75.435 | air | patent surface 19 |
| 19 | sphere | -161.3 | 22 | SiO2 | patent surface 20 |
| 20 | sphere | -184.047 | 2 | air | patent surface 21 |
| 21 | sphere | -414.28 | -2 | mirror | concave mirror, patent surface 22 |
| 22 | sphere | -184.047 | -22 | SiO2 | patent surface 23 |
| 23 | sphere | -161.3 | -75.435 | air | patent surface 24 |
| 24 | sphere | infinity | 64.691 | mirror | flat mirror, drawn straight, patent surface 25 |
| 25 | sphere | 72.301 | 17 | CaF2 | patent surface 26 |
| 26 | sphere | 150.614 | 11 | air | patent surface 27 |
| 27 | sphere | -159.386 | 11 | SiO2 | patent surface 28 |
| 28 | sphere | 7177.924 | 3.3 | air | patent surface 29 |
| 29 | sphere | 161.829 | 13.8 | CaF2 | patent surface 30 |
| 30 | sphere | -197.51 | 0.2 | air | patent surface 31 |
| 31 | sphere | 124.113 | 11.096 | SiO2 | patent surface 32 |
| 32 | sphere | 33.879 | 1 | air | patent surface 33 |
| 33 | sphere | 34.202 | 19 | CaF2 | patent surface 34 |
| 34 | sphere | 196.355 | 1.2 | air | patent surface 35 |
| 35 | sphere | 92.275 | 12.8 | CaF2 | patent surface 36 |
| 36 | sphere | 310.07 | 17.381 | air | patent surface 37 |
| 37 | sphere | infinity |  |  | image |

Index at 248 nm, as printed: SiO2 (fused silica) 1.50855, CaF2 (calcium fluoride) 1.46799. A mirror
sends the light back into the material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.2 |  | 0.0008 | printed | text |
| bf | paraxial image from the last surface of the table |  | 17.381 | mm | 0.02 | printed | the last distance of the table |
| na_image | numerical aperture at the image | axis | 0.4 |  | 0.004 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light on the axis meets within less than 0.1 waves at the best focus, so the whole table is
  right.
- Stop: the text does not name one. The concave mirror, surface 21, is a natural place, because the
  light is almost parallel in front of it.
- Field: the patent gives a circle of 20 mm diameter on the wafer.
- A half-transparent mirror sends the light to the side. The table is drawn straight, without the
  angles. The patent turns the sign of the distances at each reflection, and so does this file.
- A thin quarter-wave plate is left out in the patent too.
- The table was read by an AI from the text of the patent and traced before it was taken.
