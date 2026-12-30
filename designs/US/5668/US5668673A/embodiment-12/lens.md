# Catadioptric lithography lens for 248 nm, 4 times smaller, NA 0.4

- lens: US5668673A/embodiment-12
- source: US5668673A
- example: Embodiment 12, Table 12, in text.md
- type: lithography, mirrors and lenses
- elements: 16
- surfaces: sphere, mirror
- materials: fused silica
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.4
- object_field_mm: 194.0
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

- Object at a distance of 400.975 from surface 1.
- Stop: not given in the text. Use surface 11. No expected value depends on it.
- Numerical aperture at the object 0.1.
- Field: image heights up to 24.25.
- Image: surface 33, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 3191.354 | 33 | 1.508385 | patent surface 1 |
| 2 | sphere | -448.984 | 15.428 | air | patent surface 2 |
| 3 | sphere | 223.181 | 64.645 | 1.508385 | patent surface 3 |
| 4 | sphere | -4151.509 | 12.219 | air | patent surface 4 |
| 5 | sphere | 11253.765 | 49.299 | 1.508385 | patent surface 5 |
| 6 | sphere | 461.799 | 16.133 | air | patent surface 6 |
| 7 | sphere | -1336.016 | 48.239 | 1.508385 | patent surface 7 |
| 8 | sphere | 158.062 | 281.551 | air | patent surface 8 |
| 9 | sphere | -312.94 | 20.065 | 1.508385 | patent surface 9 |
| 10 | sphere | -441.735 | 538.318 | air | patent surface 10 |
| 11 | sphere | -919.752 | -538.318 | mirror | concave mirror, patent surface 11 |
| 12 | sphere | -441.735 | -20.065 | 1.508385 | patent surface 12 |
| 13 | sphere | -312.94 | -247.755 | air | patent surface 13 |
| 14 | sphere | -132.399 | -22.942 | 1.508385 | patent surface 14 |
| 15 | sphere | -127.754 | -104.702 | air | patent surface 15 |
| 16 | sphere | 134.695 | -14.42 | 1.508385 | patent surface 16 |
| 17 | sphere | 11180.397 | -23.49 | air | patent surface 17 |
| 18 | sphere | 160.735 | -29.211 | 1.508385 | patent surface 18 |
| 19 | sphere | 163.686 | -0.1 | air | patent surface 19 |
| 20 | sphere | 1939.06 | -37.447 | 1.508385 | patent surface 20 |
| 21 | sphere | 239.738 | -905.619 | air | patent surface 21 |
| 22 | sphere | 1073.545 | 806.574 | mirror | concave mirror, patent surface 22 |
| 23 | sphere | 89.424 | 16.314 | 1.508385 | patent surface 23 |
| 24 | sphere | 82.394 | 13.739 | air | patent surface 24 |
| 25 | sphere | 612.232 | 15 | 1.508385 | patent surface 25 |
| 26 | sphere | -1320.781 | 0.1 | air | patent surface 26 |
| 27 | sphere | 86.666 | 25.509 | 1.508385 | patent surface 27 |
| 28 | sphere | -1224.142 | 4.77 | air | patent surface 28 |
| 29 | sphere | -224.139 | 36.31 | 1.508385 | patent surface 29 |
| 30 | sphere | -236.345 | 0.589 | air | patent surface 30 |
| 31 | sphere | 165.225 | 24.171 | 1.508385 | patent surface 31 |
| 32 | sphere | 43423.922 | 15 | air | patent surface 32 |
| 33 | sphere | infinity |  |  | image |

The number in the material column is the index at 248 nm. A mirror sends the light back into the
material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.25 |  | 0.001 | printed | text |
| bf | paraxial image from the last surface of the table |  | 15 | mm | 0.02 | printed | the last distance of the table |
| na_image | numerical aperture at the image | axis | 0.4 |  | 0.004 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not name one. It says that the first lens group keeps the light telecentric.
  With the stop at surface 11 the middle rays reach the image nearly straight and the ring that is
  used stays sharp, so that is the best guess.
- The light on the axis meets within less than 0.1 waves at the best focus, so the whole table is
  right.
- Field: a ring on one side of the axis. Its middle is 24.25 mm from the axis. That is taken as the
  height on the wafer.
- The flat mirrors that turn the light are left out in the table of the patent too.
- The table was read by an AI from the text of the patent and traced before it was taken.
