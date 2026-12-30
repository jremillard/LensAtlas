# Catadioptric lithography lens for 217 nm, 4 times smaller, NA 0.45

- lens: US5668673A/embodiment-13
- source: US5668673A
- example: Embodiment 13, Table 13, in text.md
- type: lithography, mirrors and lenses
- elements: 17
- surfaces: sphere, mirror
- materials: fused silica and calcium fluoride
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.45
- object_field_mm: 160
- wavelength_um: 0.217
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
- The material column gives the index at 217 nm, the wavelength of the laser, as printed.

## System

- Object at a distance of 195.426 from surface 1.
- Stop: not given in the text. Use surface 21. No expected value depends on it.
- Numerical aperture at the object 0.1125.
- Field: image heights up to 20.
- Image: surface 35, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 28.24 | 1.53126 | patent surface 1 |
| 2 | sphere | -357.547 | 0.1 | air | patent surface 2 |
| 3 | sphere | 230.557 | 40 | 1.53126 | patent surface 3 |
| 4 | sphere | 511.28 | 127.69 | air | patent surface 4 |
| 5 | sphere | 878.395 | 15 | 1.53126 | patent surface 5 |
| 6 | sphere | 147.119 | 30 | air | patent surface 6 |
| 7 | sphere | -460.235 | 21.395 | 1.53126 | patent surface 7 |
| 8 | sphere | -331.076 | 503.034 | air | patent surface 8 |
| 9 | sphere | -249.818 | 20 | 1.53126 | patent surface 9 |
| 10 | sphere | -339.471 | 197.664 | air | patent surface 10 |
| 11 | sphere | -788.338 | -197.664 | mirror | concave mirror, patent surface 11 |
| 12 | sphere | -339.471 | -20 | 1.53126 | patent surface 12 |
| 13 | sphere | -249.818 | -476.065 | air | patent surface 13 |
| 14 | sphere | -190.475 | -35 | 1.53126 | patent surface 14 |
| 15 | sphere | -519.43 | -34.164 | air | patent surface 15 |
| 16 | sphere | -5178.591 | -15 | 1.48295 | patent surface 16 |
| 17 | sphere | -168.466 | -237.584 | air | patent surface 17 |
| 18 | sphere | 210.704 | -9.79 | 1.53126 | patent surface 18 |
| 19 | sphere | 200 | -800.1 | air | patent surface 19 |
| 20 | sphere | 1107.209 | 800.1 | mirror | concave mirror, patent surface 20 |
| 21 | sphere | 198.147 | 14.809 | 1.48295 | patent surface 21 |
| 22 | sphere | 372.888 | 0.1 | air | patent surface 22 |
| 23 | sphere | 129.33 | 25.653 | 1.53126 | patent surface 23 |
| 24 | sphere | 557.405 | 0.1 | air | patent surface 24 |
| 25 | sphere | 444.552 | 14.301 | 1.48295 | patent surface 25 |
| 26 | sphere | -3249.866 | 7.298 | air | patent surface 26 |
| 27 | sphere | -295.228 | 8 | 1.53126 | patent surface 27 |
| 28 | sphere | 206.396 | 0.1 | air | patent surface 28 |
| 29 | sphere | 206.202 | 25.53 | 1.48295 | patent surface 29 |
| 30 | sphere | -284.38 | 0.1 | air | patent surface 30 |
| 31 | sphere | 141.752 | 45 | 1.53126 | patent surface 31 |
| 32 | sphere | 72.518 | 1.447 | air | patent surface 32 |
| 33 | sphere | 80.818 | 40 | 1.53126 | patent surface 33 |
| 34 | sphere | -1726.119 | 15 | air | patent surface 34 |
| 35 | sphere | infinity |  |  | image |

The number in the material column is the index at 217 nm. A mirror sends the light back into the
material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.25 |  | 0.001 | printed | text |
| bf | paraxial image from the last surface of the table |  | 15 | mm | 0.02 | printed | the last distance of the table |
| na_image | numerical aperture at the image | axis | 0.45 |  | 0.0045 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not name one. It says that the first lens group keeps the light telecentric.
  With the stop at surface 21 the middle rays reach the image nearly straight and the ring that is
  used stays sharp, so that is the best guess.
- The light on the axis meets within less than 0.1 waves at the best focus, so the whole table is
  right.
- Field: a ring on one side of the axis. Its middle is 20 mm from the axis, on the wafer.
- The flat mirrors that turn the light are left out in the table of the patent too.
- The table was read by an AI from the text of the patent and traced before it was taken.
