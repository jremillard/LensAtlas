# Catadioptric lithography lens for 248 nm, 4 times smaller, NA 0.45

- lens: US5668673A/embodiment-10
- source: US5668673A
- example: Embodiment 10, Table 10, in text.md
- type: lithography, mirrors and lenses
- elements: 15
- surfaces: sphere, even asphere, mirror
- materials: fused silica
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.45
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 414.498 from surface 1.
- Stop: not given in the text. Use surface 9. No expected value depends on it.
- Numerical aperture at the object 0.1125.
- Field: image heights up to 24.25.
- Image: surface 31, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 8211.322 | 38.636 | 1.508385 | patent surface 1 |
| 2 | sphere | -439.506 | 0.1 | air | patent surface 2 |
| 3 | sphere | 239.531 | 74.172 | 1.508385 | patent surface 3 |
| 4 | sphere | 1059.356 | 0.1 | air | patent surface 4 |
| 5 | sphere | 220.874 | 71.349 | 1.508385 | patent surface 5 |
| 6 | sphere | 192.087 | 28.244 | air | patent surface 6 |
| 7 | sphere | 9114.936 | 13.285 | 1.508385 | patent surface 7 |
| 8 | sphere | 135.907 | 347.569 | air | patent surface 8 |
| 9 | sphere | -236.652 | 19.683 | 1.508385 | patent surface 9 |
| 10 | sphere | -287.731 | 551.277 | air | patent surface 10 |
| 11 | even asphere | -1024.933 | -551.277 | mirror | concave mirror, patent surface 11 |
| 12 | sphere | -287.731 | -19.683 | 1.508385 | patent surface 12 |
| 13 | sphere | -236.652 | -314.837 | air | patent surface 13 |
| 14 | sphere | -149.845 | -31.308 | 1.508385 | patent surface 14 |
| 15 | sphere | -137.269 | -33.137 | air | patent surface 15 |
| 16 | sphere | 257.207 | -10 | 1.508385 | patent surface 16 |
| 17 | sphere | -315.674 | -37.792 | air | patent surface 17 |
| 18 | sphere | -459.634 | -27.954 | 1.508385 | patent surface 18 |
| 19 | sphere | 431.125 | -848.56 | air | patent surface 19 |
| 20 | even asphere | 1044.12 | 752.496 | mirror | concave mirror, patent surface 20 |
| 21 | sphere | 106.792 | 12 | 1.508385 | patent surface 21 |
| 22 | sphere | 105.55 | 24.044 | air | patent surface 22 |
| 23 | sphere | 344.933 | 16.641 | 1.508385 | patent surface 23 |
| 24 | sphere | -1397.225 | 0.1 | air | patent surface 24 |
| 25 | sphere | 105.435 | 30.284 | 1.508385 | patent surface 25 |
| 26 | sphere | 890.603 | 8.066 | air | patent surface 26 |
| 27 | sphere | -297.345 | 32.551 | 1.508385 | patent surface 27 |
| 28 | sphere | -486.516 | 1.643 | air | patent surface 28 |
| 29 | sphere | 154.666 | 44.945 | 1.508385 | patent surface 29 |
| 30 | sphere | -706.316 | 24.77 | air | patent surface 30 |
| 31 | sphere | infinity |  |  | image |

The number in the material column is the index at 248 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 3.95493E-13 | 1.68923E-17 | 3.38178E-23 | 1.34005E-27 |
| 20 | 0 | -3.4099E-11 | -1.16056E-16 | -2.45212E-22 | -2.60273E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.25 |  | 0.001 | printed | text |
| bf | paraxial image from the last surface of the table |  | 24.77 | mm | 0.027 | printed | the last distance of the table |
| na_image | numerical aperture at the image | axis | 0.45 |  | 0.0045 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not name one. It says that the first lens group keeps the light telecentric.
  With the stop at surface 9 the middle rays reach the image nearly straight and the ring that is
  used stays sharp, so that is the best guess.
- The light on the axis meets within 0.1 waves at the best focus, so the whole table is right.
- Aspheres: the patent uses 1 - κ in place of K, so κ = 1 is K = 0. It counts the height in the
  direction of the light, so the terms have the other sign here for the mirrors.
- Field: a ring on one side of the axis. Its middle is 24.25 mm from the axis. That is taken as the
  height on the wafer.
- The flat mirrors that turn the light are left out in the table of the patent too.
- The table was read by an AI from the text of the patent and traced before it was taken.
