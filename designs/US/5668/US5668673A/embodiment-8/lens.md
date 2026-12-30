# Catadioptric lithography lens for 248 nm, 4 times smaller, NA 0.3

- lens: US5668673A/embodiment-8
- source: US5668673A
- example: Embodiment 8, Table 8, in text.md
- type: lithography, mirrors and lenses
- elements: 16
- surfaces: sphere, mirror
- materials: fused silica and calcium fluoride
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.3
- object_field_mm: 160
- wavelength_um: 0.248
- reading: AI

## Description

A reduction lens for the exposure machines that print computer chips, by Nikon, from the patent
"Catadioptric reduction projection optical system". Two concave mirrors and lenses: a first group of
lenses and a mirror make a picture in between, and the second mirror and the last lenses make the
smaller picture on the wafer. Only a ring beside the axis is used.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 248 nm, the wavelength of the laser, as printed.

## System

- Object at a distance of 196.018 from surface 1.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Numerical aperture at the object 0.075.
- Field: image heights up to 20.
- Image: surface 33, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -5157.341 | 35 | 1.508385 | patent surface 1 |
| 2 | sphere | -342.424 | 264.35 | air | patent surface 2 |
| 3 | sphere | 418.888 | 35 | 1.508385 | patent surface 3 |
| 4 | sphere | -2971.961 | 0.1 | air | patent surface 4 |
| 5 | sphere | 479.951 | 35 | 1.508385 | patent surface 5 |
| 6 | sphere | 219.08 | 314.8 | air | patent surface 6 |
| 7 | sphere | -194.621 | 18 | 1.508385 | patent surface 7 |
| 8 | sphere | -370.491 | 159.4 | air | patent surface 8 |
| 9 | sphere | -586.251 | -159.4 | mirror | concave mirror, patent surface 9 |
| 10 | sphere | -370.491 | -18 | 1.508385 | patent surface 10 |
| 11 | sphere | -194.621 | -187.6 | air | patent surface 11 |
| 12 | sphere | -275.679 | -35.5 | 1.508385 | patent surface 12 |
| 13 | sphere | 507.601 | -112.35 | air | patent surface 13 |
| 14 | sphere | 144.909 | -6.5 | 1.508385 | patent surface 14 |
| 15 | sphere | -700.764 | -35.7 | air | patent surface 15 |
| 16 | sphere | 198.506 | -35 | 1.508385 | patent surface 16 |
| 17 | sphere | 137.057 | -793.6 | air | patent surface 17 |
| 18 | sphere | 934.699 | 697.1 | mirror | concave mirror, patent surface 18 |
| 19 | sphere | 167.048 | 23.8 | 1.467877 | patent surface 19 |
| 20 | sphere | -305.25 | 3.25 | air | patent surface 20 |
| 21 | sphere | -269.515 | 6.5 | 1.508385 | patent surface 21 |
| 22 | sphere | 1602.279 | 0.1 | air | patent surface 22 |
| 23 | sphere | 83.085 | 35 | 1.467871 | patent surface 23 |
| 24 | sphere | 534.963 | 8 | air | patent surface 24 |
| 25 | sphere | -2442.622 | 28.5 | 1.508385 | patent surface 25 |
| 26 | sphere | 51.803 | 1.35 | air | patent surface 26 |
| 27 | sphere | 52.498 | 23.6 | 1.467877 | patent surface 27 |
| 28 | sphere | 895.515 | 0.1 | air | patent surface 28 |
| 29 | sphere | 159.859 | 23.4 | 1.467877 | patent surface 29 |
| 30 | sphere | 1657.174 | 0.1 | air | patent surface 30 |
| 31 | sphere | 216.018 | 7.5 | 1.508385 | patent surface 31 |
| 32 | sphere | 434.319 | 15 | air | patent surface 32 |
| 33 | sphere | infinity |  |  | image |

The number in the material column is the index at 248 nm. A mirror sends the light back into the
material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.25 |  | 0.001 | printed | text |
| bf | paraxial image from the last surface of the table |  | 15 | mm | 0.02 | printed | the last distance of the table |
| na_image | numerical aperture at the image | axis | 0.3 |  | 0.003 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not name one. It says that the first lens group keeps the light telecentric.
  With the stop at surface 7 the middle rays reach the image nearly straight and the ring that is
  used stays sharp, so that is the best guess.
- Surface 12: the patent prints the distance 35.5 without the minus sign that all distances on this
  side have. With -35.5 everything fits.
- The light on the axis meets within less than 0.1 waves at the best focus, so the whole table is
  right.
- Surface 23 has the index 1.467871 in the patent, the other fluorite lenses 1.467877. Kept as
  printed.
- Field: a ring on one side of the axis. Its middle is 20 mm from the axis. That is taken as the
  height on the wafer.
- The flat mirrors that turn the light are left out in the table of the patent too.
- The table was read by an AI from the text of the patent and traced before it was taken.
