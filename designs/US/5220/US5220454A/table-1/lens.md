# Catadioptric lithography lens for 248 nm, 5 times smaller, NA 0.45

- lens: US5220454A/table-1
- source: US5220454A
- example: The table, FIG. 8, in text.md
- type: lithography, mirrors and lenses
- elements: 17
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
"Cata-dioptric reduction projection optical system". Lenses, a beam splitter and a concave mirror:
the mirror does most of the focusing without color errors, and the light goes back through or off
the beam splitter to the last lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Materials are given by name. The index is that at 248 nm, the wavelength of the laser, as printed.

## System

- Object at a distance of 55 from surface 1.
- Stop: not given in the text. Use surface 19. No expected value depends on it.
- Numerical aperture at the object 0.09.
- Field: image heights up to 10.
- Image: surface 37, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 453.955 | 20 | SiO2 | patent surface 2 |
| 2 | sphere | -169.744 | 3 | air | patent surface 3 |
| 3 | sphere | -462.348 | 29 | SiO2 | patent surface 4 |
| 4 | sphere | 197.498 | 331.069 | air | patent surface 5 |
| 5 | sphere | 3251.302 | 20 | SiO2 | patent surface 6 |
| 6 | sphere | 351.924 | 24.484 | air | patent surface 7 |
| 7 | sphere | -148.313 | 20 | SiO2 | patent surface 8 |
| 8 | sphere | -145.908 | 75.383 | air | patent surface 9 |
| 9 | sphere | 1165.673 | 30 | SiO2 | patent surface 10 |
| 10 | sphere | -255.389 | 4 | air | patent surface 11 |
| 11 | sphere | -336.804 | 27 | CaF2 | patent surface 12 |
| 12 | sphere | 305.312 | 3 | air | patent surface 13 |
| 13 | sphere | 350.192 | 31 | SiO2 | patent surface 14 |
| 14 | sphere | -431.917 | 11.987 | air | patent surface 15 |
| 15 | sphere | infinity | 216 | SiO2 | patent surface 16 |
| 16 | sphere | infinity | 15 | air | patent surface 17 |
| 17 | sphere | -204.923 | 25 | SiO2 | patent surface 18 |
| 18 | sphere | -634.284 | 4.2 | air | patent surface 19 |
| 19 | sphere | -419.364 | -4.2 | mirror | concave mirror, patent surface 20 |
| 20 | sphere | -634.284 | -25 | SiO2 | patent surface 21 |
| 21 | sphere | -204.923 | -15 | air | patent surface 22 |
| 22 | sphere | infinity | -116 | SiO2 | patent surface 23 |
| 23 | sphere | infinity | 98 | mirror | flat mirror, drawn straight, patent surface 24 |
| 24 | sphere | infinity | 3.989 | air | patent surface 25 |
| 25 | sphere | 152.202 | 28 | CaF2 | patent surface 26 |
| 26 | sphere | -329.93 | 5 | air | patent surface 27 |
| 27 | sphere | -207.876 | 17 | SiO2 | patent surface 28 |
| 28 | sphere | 356.057 | 0.3 | air | patent surface 29 |
| 29 | sphere | 200.603 | 15.5 | CaF2 | patent surface 30 |
| 30 | sphere | -340.783 | 0.4 | air | patent surface 31 |
| 31 | sphere | 57.413 | 25.5 | CaF2 | patent surface 32 |
| 32 | sphere | 1411.592 | 3 | air | patent surface 33 |
| 33 | sphere | 2276.589 | 12.9 | SiO2 | patent surface 34 |
| 34 | sphere | 34.616 | 5.412 | air | patent surface 35 |
| 35 | sphere | 42.071 | 27.7 | CaF2 | patent surface 36 |
| 36 | sphere | 1437.73 | 12 | air | patent surface 37 |
| 37 | sphere | infinity |  |  | image |

Index at 248 nm, as printed: SiO2 (fused silica) 1.50855, CaF2 (calcium fluoride) 1.46799. A mirror
sends the light back into the material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.2 |  | 0.0008 | printed | text |
| bf | paraxial image from the last surface of the table |  | 12 | mm | 0.02 | printed | the last distance of the table |
| na_image | numerical aperture at the image | axis | 0.45 |  | 0.0045 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light on the axis meets within less than 0.1 waves at the best focus, so the whole table is
  right.
- Stop: the text does not name one. The concave mirror, surface 19, is a natural place, because the
  light is almost parallel in front of it.
- Field: the patent gives a circle of 20 mm diameter on the wafer.
- A half-transparent mirror sends the light to the side. The table is drawn straight, without the
  angles. The patent turns the sign of the distances at each reflection, and so does this file.
- A thin quarter-wave plate is left out in the patent too.
- The table was read by an AI from the text of the patent and traced before it was taken.
