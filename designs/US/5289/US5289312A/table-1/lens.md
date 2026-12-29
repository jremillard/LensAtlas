# Catadioptric lithography lens for 248 nm, 5 times smaller, NA 0.45

- lens: US5289312A/table-1
- source: US5289312A
- example: Table 1, FIG. 2, in text.md
- type: lithography, mirrors and lenses
- elements: 16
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

- Object at a distance of 160.328 from surface 1.
- Stop: 30 behind surface 18, the middle of the space.
- Numerical aperture at the object 0.09.
- Field: image heights up to 10.
- Image: surface 35, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 226.29 | 20 | CaF2 | patent surface 2 |
| 2 | sphere | 112.74 | 12 | air | patent surface 3 |
| 3 | sphere | 186.919 | 28 | SiO2 | patent surface 4 |
| 4 | sphere | -267.368 | 48.845 | air | patent surface 5 |
| 5 | sphere | 203.766 | 30 | SiO2 | patent surface 6 |
| 6 | sphere | -153.468 | 2 | air | patent surface 7 |
| 7 | sphere | -235.2 | 15 | CaF2 | patent surface 8 |
| 8 | sphere | 105.304 | 45.805 | air | patent surface 9 |
| 9 | sphere | -154.442 | 18 | CaF2 | patent surface 10 |
| 10 | sphere | 661.852 | 128.795 | air | patent surface 11 |
| 11 | sphere | infinity | -85.5 | mirror | flat mirror, drawn straight, patent surface 12 |
| 12 | sphere | 156.613 | -24 | SiO2 | patent surface 13 |
| 13 | sphere | 303.843 | -34 | air | patent surface 14 |
| 14 | sphere | 425.644 | 34 | mirror | concave mirror, patent surface 15 |
| 15 | sphere | 303.843 | 24 | SiO2 | patent surface 16 |
| 16 | sphere | 156.613 | 85.5 | air | patent surface 17 |
| 17 | sphere | infinity | 20 | SiO2 | patent surface 18 |
| 18 | sphere | infinity | 60 | air | patent surface 19 |
| 19 | sphere | 296.017 | 20 | CaF2 | patent surface 20 |
| 20 | sphere | -3775.726 | 8.5 | air | patent surface 21 |
| 21 | sphere | 132.037 | 20 | CaF2 | patent surface 22 |
| 22 | sphere | 386.661 | 80.662 | air | patent surface 23 |
| 23 | sphere | 90.751 | 16.727 | CaF2 | patent surface 24 |
| 24 | sphere | 1020.086 | 4.6 | air | patent surface 25 |
| 25 | sphere | -378.373 | 11 | SiO2 | patent surface 26 |
| 26 | sphere | 51.955 | 0.4 | air | patent surface 27 |
| 27 | sphere | 51.881 | 19 | CaF2 | patent surface 28 |
| 28 | sphere | -402.49 | 0.2 | air | patent surface 29 |
| 29 | sphere | 66.487 | 11.242 | CaF2 | patent surface 30 |
| 30 | sphere | 383.884 | 1 | air | patent surface 31 |
| 31 | sphere | 580 | 10 | SiO2 | patent surface 32 |
| 32 | sphere | 39.378 | 1.6 | air | patent surface 33 |
| 33 | sphere | 43.274 | 13 | CaF2 | patent surface 34 |
| 34 | sphere | 514.049 | 14.381 | air | patent surface 35 |
| 35 | sphere | infinity |  |  | image |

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
- Stop: the patent puts a stop between the half-transparent mirror and the last lens group and gives
  no distance. That is the space of 60 mm behind surface 18, and its middle is used.
- Field: the patent gives a circle of 20 mm diameter on the wafer.
- A half-transparent mirror sends the light to the side. The table is drawn straight, without the
  angles. The patent turns the sign of the distances at each reflection, and so does this file.
- A thin quarter-wave plate is left out in the patent too.
- The table was read by an AI from the text of the patent and traced before it was taken.
