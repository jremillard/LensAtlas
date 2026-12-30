# Catadioptric lithography lens for 248 nm, 5 times smaller, NA 0.45

- lens: US5668673A/embodiment-5
- source: US5668673A
- example: Embodiment 5, Table 5, in text.md
- type: lithography, mirrors and lenses
- elements: 16
- surfaces: sphere, mirror
- materials: fused silica
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.45
- object_field_mm: 200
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

- Object at a distance of 256.414 from surface 1.
- Stop: not given in the text. Use surface 19. No expected value depends on it.
- Numerical aperture at the object 0.09.
- Field: image heights up to 20.
- Image: surface 33, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 571.882 | 35 | 1.5089 | patent surface 1 |
| 2 | sphere | -1107.127 | 13.569 | air | patent surface 2 |
| 3 | sphere | 286.383 | 38 | 1.5089 | patent surface 3 |
| 4 | sphere | 2061.034 | 143.443 | air | patent surface 4 |
| 5 | sphere | 323.826 | 20 | 1.5089 | patent surface 5 |
| 6 | sphere | 134.427 | 535 | air | patent surface 6 |
| 7 | sphere | -816.864 | -800 | mirror | concave mirror, patent surface 7 |
| 8 | sphere | -435.732 | -25 | 1.5089 | patent surface 8 |
| 9 | sphere | -664.126 | -96.462 | air | patent surface 9 |
| 10 | sphere | 231.231 | -25 | 1.5089 | patent surface 10 |
| 11 | sphere | 750.143 | -107.12 | air | patent surface 11 |
| 12 | sphere | -622.742 | -59 | 1.5089 | patent surface 12 |
| 13 | sphere | 723.951 | -616.105 | air | patent surface 13 |
| 14 | sphere | 259.861 | -25 | 1.5089 | patent surface 14 |
| 15 | sphere | 891.669 | -28.536 | air | patent surface 15 |
| 16 | sphere | 537.817 | 28.536 | mirror | concave mirror, patent surface 16 |
| 17 | sphere | 891.669 | 25 | 1.5089 | patent surface 17 |
| 18 | sphere | 259.861 | 602.523 | air | patent surface 18 |
| 19 | sphere | -1642.894 | 12.745 | 1.5089 | patent surface 19 |
| 20 | sphere | -356.71 | 2 | air | patent surface 20 |
| 21 | sphere | 166.981 | 32.465 | 1.5089 | patent surface 21 |
| 22 | sphere | -4368.603 | 0.201 | air | patent surface 22 |
| 23 | sphere | 188.353 | 14.825 | 1.5089 | patent surface 23 |
| 24 | sphere | 489.91 | 10.157 | air | patent surface 24 |
| 25 | sphere | -401.443 | 10.22 | 1.5089 | patent surface 25 |
| 26 | sphere | 370.153 | 3.669 | air | patent surface 26 |
| 27 | sphere | 1112.37 | 53.78 | 1.5089 | patent surface 27 |
| 28 | sphere | -387.055 | 0.1 | air | patent surface 28 |
| 29 | sphere | 106.932 | 70.805 | 1.5089 | patent surface 29 |
| 30 | sphere | 329.2 | 0.1 | air | patent surface 30 |
| 31 | sphere | 153.221 | 12.34 | 1.5089 | patent surface 31 |
| 32 | sphere | 983.363 | 10 | air | patent surface 32 |
| 33 | sphere | infinity |  |  | image |

The number in the material column is the index at 248 nm. A mirror sends the light back into the
material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.2 |  | 0.0008 | printed | text |
| bf | paraxial image from the last surface of the table |  | 10 | mm | 0.023 | printed | the last distance of the table |
| na_image | numerical aperture at the image | axis | 0.45 |  | 0.0045 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not name one. It says that the first lens group keeps the light telecentric.
  With the stop at surface 19 the middle rays reach the image nearly straight and the ring that is
  used stays sharp, so that is the best guess.
- The light on the axis meets within 0.5 waves at the best focus.
- Field: a ring on one side of the axis. Its middle is 20 mm from the axis. That is taken as the
  height on the wafer.
- The flat mirrors that turn the light are left out in the table of the patent too.
- The table was read by an AI from the text of the patent and traced before it was taken.
