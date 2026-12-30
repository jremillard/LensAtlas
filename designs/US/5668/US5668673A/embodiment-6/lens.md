# Catadioptric lithography lens for 193 nm, 5 times smaller, NA 0.45

- lens: US5668673A/embodiment-6
- source: US5668673A
- example: Embodiment 6, Table 6, in text.md
- type: lithography, mirrors and lenses
- elements: 16
- surfaces: sphere, mirror
- materials: fused silica and calcium fluoride
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.45
- object_field_mm: 200
- wavelength_um: 0.193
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
- The material column gives the index at 193 nm, the wavelength of the laser, as printed.

## System

- Object at a distance of 169.405 from surface 1.
- Stop: not given in the text. Use surface 19. No expected value depends on it.
- Numerical aperture at the object 0.09.
- Field: image heights up to 20.
- Image: surface 33, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 901.701 | 30.575 | 1.560194 | patent surface 1 |
| 2 | sphere | -510.578 | 65.853 | air | patent surface 2 |
| 3 | sphere | 220.954 | 60 | 1.560194 | patent surface 3 |
| 4 | sphere | 318.898 | 110 | air | patent surface 4 |
| 5 | sphere | 295.985 | 33.35 | 1.560194 | patent surface 5 |
| 6 | sphere | 109.856 | 544.112 | air | patent surface 6 |
| 7 | sphere | -644.876 | -578.247 | mirror | concave mirror, patent surface 7 |
| 8 | sphere | 125.313 | -20 | 1.560194 | patent surface 8 |
| 9 | sphere | -19308.942 | -133.068 | air | patent surface 9 |
| 10 | sphere | 285.898 | -40.367 | 1.560194 | patent surface 10 |
| 11 | sphere | 239.639 | -32.56 | air | patent surface 11 |
| 12 | sphere | 838.75 | -48.824 | 1.560194 | patent surface 12 |
| 13 | sphere | 270 | -413.387 | air | patent surface 13 |
| 14 | sphere | 690.339 | -20 | 1.560194 | patent surface 14 |
| 15 | sphere | 1371.252 | -85.603 | air | patent surface 15 |
| 16 | sphere | 769.864 | 85.603 | mirror | concave mirror, patent surface 16 |
| 17 | sphere | 1371.252 | 20 | 1.560194 | patent surface 17 |
| 18 | sphere | 690.339 | 478.013 | air | patent surface 18 |
| 19 | sphere | 193.08 | 19.107 | 1.501375 | patent surface 19 |
| 20 | sphere | -330.493 | 3.128 | air | patent surface 20 |
| 21 | sphere | -237.62 | 4.8 | 1.560194 | patent surface 21 |
| 22 | sphere | -404.696 | 0.1 | air | patent surface 22 |
| 23 | sphere | 84.943 | 25.587 | 1.501375 | patent surface 23 |
| 24 | sphere | -168.592 | 0.362 | air | patent surface 24 |
| 25 | sphere | -164.717 | 13.099 | 1.560194 | patent surface 25 |
| 26 | sphere | -296.532 | 2.263 | air | patent surface 26 |
| 27 | sphere | -201.221 | 24.203 | 1.501375 | patent surface 27 |
| 28 | sphere | -184.897 | 0.552 | air | patent surface 28 |
| 29 | sphere | -353.513 | 16.515 | 1.560194 | patent surface 29 |
| 30 | sphere | -514.935 | 0.691 | air | patent surface 30 |
| 31 | sphere | 170.098 | 29.846 | 1.560194 | patent surface 31 |
| 32 | sphere | 642.145 | 6.065 | air | patent surface 32 |
| 33 | sphere | infinity |  |  | image |

The number in the material column is the index at 193 nm. A mirror sends the light back into the
material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.2 |  | 0.0008 | printed | text |
| bf | paraxial image from the last surface of the table |  | 6.065 | mm | 0.02 | printed | the last distance of the table |
| na_image | numerical aperture at the image | axis | 0.45 |  | 0.0045 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not name one. It says that the first lens group keeps the light telecentric.
  With the stop at surface 19 the middle rays reach the image nearly straight and the ring that is
  used stays sharp, so that is the best guess.
- Surface 21: the patent prints the radius 237.62. With -237.62 the magnification is 0.2000, the
  image lies at the printed place and the light on the axis meets within 0.2 waves. As printed, the
  magnification is 0.157. So the sign is corrected here.
- The light on the axis meets within 0.1 waves at the best focus, so the whole table is right.
- Field: a ring on one side of the axis. Its middle is 20 mm from the axis. That is taken as the
  height on the wafer.
- The flat mirrors that turn the light are left out in the table of the patent too.
- The table was read by an AI from the text of the patent and traced before it was taken.
