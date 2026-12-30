# Catadioptric lithography lens for 248 nm, 4 times smaller, NA 0.5

- lens: US5668673A/embodiment-9
- source: US5668673A
- example: Embodiment 9, Table 9, in text.md
- type: lithography, mirrors and lenses
- elements: 17
- surfaces: sphere, even asphere, mirror
- materials: fused silica and calcium fluoride
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.5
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

- Object at a distance of 537.071 from surface 1.
- Stop: not given in the text. Use surface 21. No expected value depends on it.
- Numerical aperture at the object 0.125.
- Field: image heights up to 24.25.
- Image: surface 35, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -13337.695 | 38.029 | 1.508385 | patent surface 1 |
| 2 | sphere | -559.442 | 0.1 | air | patent surface 2 |
| 3 | sphere | 329.313 | 71.406 | 1.508385 | patent surface 3 |
| 4 | sphere | 4423.247 | 0.1 | air | patent surface 4 |
| 5 | sphere | 208.809 | 57 | 1.508385 | patent surface 5 |
| 6 | sphere | 247.488 | 54.831 | air | patent surface 6 |
| 7 | sphere | 889.869 | 50 | 1.508385 | patent surface 7 |
| 8 | sphere | 140.636 | 362.13 | air | patent surface 8 |
| 9 | sphere | -277.199 | 15 | 1.508385 | patent surface 9 |
| 10 | sphere | -485.421 | 540.415 | air | patent surface 10 |
| 11 | sphere | -1017.359 | -540.415 | mirror | concave mirror, patent surface 11 |
| 12 | sphere | -485.421 | -15 | 1.508385 | patent surface 12 |
| 13 | sphere | -277.199 | -326.174 | air | patent surface 13 |
| 14 | sphere | -494.427 | -48.25 | 1.508385 | patent surface 14 |
| 15 | sphere | 491.077 | -38.033 | air | patent surface 15 |
| 16 | sphere | 361.893 | -10 | 1.508385 | patent surface 16 |
| 17 | sphere | -260.009 | -40.978 | air | patent surface 17 |
| 18 | sphere | -279.421 | -17.86 | 1.508385 | patent surface 18 |
| 19 | sphere | -543.231 | -934.426 | air | patent surface 19 |
| 20 | even asphere | 1153.584 | 773.262 | mirror | concave mirror, patent surface 20 |
| 21 | sphere | 187.601 | 29.381 | 1.467877 | patent surface 21 |
| 22 | sphere | -1450.353 | 6.033 | air | patent surface 22 |
| 23 | sphere | -391.392 | 9 | 1.508385 | patent surface 23 |
| 24 | sphere | 179.475 | 3.183 | air | patent surface 24 |
| 25 | sphere | 213.669 | 29.199 | 1.467877 | patent surface 25 |
| 26 | sphere | -621.952 | 0.1 | air | patent surface 26 |
| 27 | sphere | 137.369 | 29.803 | 1.508385 | patent surface 27 |
| 28 | sphere | 458.595 | 0.1 | air | patent surface 28 |
| 29 | sphere | 135.18 | 28.421 | 1.467877 | patent surface 29 |
| 30 | sphere | 268.007 | 0.1 | air | patent surface 30 |
| 31 | sphere | 121.989 | 16.84 | 1.508385 | patent surface 31 |
| 32 | sphere | 87.217 | 11.99 | air | patent surface 32 |
| 33 | sphere | 111.525 | 42.765 | 1.467877 | patent surface 33 |
| 34 | sphere | 841.067 | 19.747 | air | patent surface 34 |
| 35 | sphere | infinity |  |  | image |

The number in the material column is the index at 248 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | 0 | -9.80896E-11 | -3.74676E-16 | -8.30862E-22 | -7.05084E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.25 |  | 0.001 | printed | text |
| bf | paraxial image from the last surface of the table |  | 19.747 | mm | 0.151 | printed | the last distance of the table |
| na_image | numerical aperture at the image | axis | 0.5 |  | 0.005 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not name one. It says that the first lens group keeps the light telecentric.
  With the stop at surface 21 the middle rays reach the image nearly straight and the ring that is
  used stays sharp, so that is the best guess.
- The light on the axis meets within 0.8 waves at the best focus.
- Asphere: the patent prints κ = 1, which is K = 0. The terms have the other sign here, because it
  counts the height in the direction of the light. With the printed sign there are 79 waves.
- Field: a ring on one side of the axis. Its middle is 24.25 mm from the axis. That is taken as the
  height on the wafer.
- The flat mirrors that turn the light are left out in the table of the patent too.
- The table was read by an AI from the text of the patent and traced before it was taken.
