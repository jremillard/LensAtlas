# Catadioptric lithography lens for 248 nm, 4 times smaller, NA 0.45

- lens: US5668673A/embodiment-7
- source: US5668673A
- example: Embodiment 7, Table 7, in text.md
- type: lithography, mirrors and lenses
- elements: 16
- surfaces: sphere, mirror
- materials: fused silica and calcium fluoride
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.45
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

- Object at a distance of 196.209 from surface 1.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- Numerical aperture at the object 0.1125.
- Field: image heights up to 20.
- Image: surface 33, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -1726.924 | 54.622 | 1.508385 | patent surface 1 |
| 2 | sphere | -260.643 | 0.1 | air | patent surface 2 |
| 3 | sphere | 214.288 | 55 | 1.508385 | patent surface 3 |
| 4 | sphere | -3184.516 | 61.226 | air | patent surface 4 |
| 5 | sphere | -634.272 | 15 | 1.508385 | patent surface 5 |
| 6 | sphere | 142.779 | 209.364 | air | patent surface 6 |
| 7 | sphere | -324.815 | 20 | 1.508385 | patent surface 7 |
| 8 | sphere | -1599.83 | 223.38 | air | patent surface 8 |
| 9 | sphere | -537.154 | -223.38 | mirror | concave mirror, patent surface 9 |
| 10 | sphere | -1599.83 | -20 | 1.508385 | patent surface 10 |
| 11 | sphere | -324.815 | -355.86 | air | patent surface 11 |
| 12 | sphere | -286.947 | -55 | 1.508385 | patent surface 12 |
| 13 | sphere | 1629.963 | -101.89 | air | patent surface 13 |
| 14 | sphere | 165.609 | -15 | 1.508385 | patent surface 14 |
| 15 | sphere | -750.059 | -20.606 | air | patent surface 15 |
| 16 | sphere | 343.901 | -39.768 | 1.508385 | patent surface 16 |
| 17 | sphere | 154.033 | -630.899 | air | patent surface 17 |
| 18 | sphere | 962.895 | 630.899 | mirror | concave mirror, patent surface 18 |
| 19 | sphere | 149.915 | 32.15 | 1.467877 | patent surface 19 |
| 20 | sphere | -187.485 | 0.1 | air | patent surface 20 |
| 21 | sphere | -186.839 | 7 | 1.508385 | patent surface 21 |
| 22 | sphere | -727.375 | 0.1 | air | patent surface 22 |
| 23 | sphere | 117.358 | 20.864 | 1.508385 | patent surface 23 |
| 24 | sphere | 647.785 | 8.591 | air | patent surface 24 |
| 25 | sphere | -284.413 | 15.45 | 1.508385 | patent surface 25 |
| 26 | sphere | 193.285 | 4.3 | air | patent surface 26 |
| 27 | sphere | 388.801 | 36.187 | 1.467877 | patent surface 27 |
| 28 | sphere | -216.45 | 0.1 | air | patent surface 28 |
| 29 | sphere | 113.246 | 19.238 | 1.467877 | patent surface 29 |
| 30 | sphere | 459.066 | 0.1 | air | patent surface 30 |
| 31 | sphere | 221.661 | 33.854 | 1.508385 | patent surface 31 |
| 32 | sphere | 1502.269 | 15.4 | air | patent surface 32 |
| 33 | sphere | infinity |  |  | image |

The number in the material column is the index at 248 nm. A mirror sends the light back into the
material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.25 |  | 0.001 | printed | text |
| bf | paraxial image from the last surface of the table |  | 15.4 | mm | 0.031 | printed | the last distance of the table |
| na_image | numerical aperture at the image | axis | 0.45 |  | 0.0045 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not name one. It says that the first lens group keeps the light telecentric.
  With the stop at surface 8 the middle rays reach the image nearly straight and the ring that is
  used stays sharp, so that is the best guess.
- Surface 2: the patent prints the radius 260.643. With -260.643 the magnification is 0.2499 and the
  light on the axis meets within 0.2 waves. As printed, the magnification is 0.134. So the sign is
  corrected here.
- The light on the axis meets within 0.1 waves at the best focus, so the whole table is right.
- Field: a ring on one side of the axis. Its middle is 20 mm from the axis. That is taken as the
  height on the wafer.
- The flat mirrors that turn the light are left out in the table of the patent too.
- The table was read by an AI from the text of the patent and traced before it was taken.
