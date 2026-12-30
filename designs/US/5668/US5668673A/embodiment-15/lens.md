# Catadioptric lithography lens for 217 nm, 4 times smaller, NA 0.45

- lens: US5668673A/embodiment-15
- source: US5668673A
- example: Embodiment 15, Table 15, in text.md
- type: lithography, mirrors and lenses
- elements: 16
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

- Object at a distance of 183.527 from surface 1.
- Stop: not given in the text. Use surface 19. No expected value depends on it.
- Numerical aperture at the object 0.1125.
- Field: image heights up to 20.
- Image: surface 33, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 37.138 | 1.53126 | patent surface 1 |
| 2 | sphere | -339.043 | 0.5 | air | patent surface 2 |
| 3 | sphere | 256.545 | 17.073 | 1.53126 | patent surface 3 |
| 4 | sphere | 429.175 | 155.427 | air | patent surface 4 |
| 5 | sphere | 314.37 | 15 | 1.53126 | patent surface 5 |
| 6 | sphere | 154.417 | 504.109 | air | patent surface 6 |
| 7 | sphere | -236.577 | 20 | 1.48295 | patent surface 7 |
| 8 | sphere | -369.351 | 266.233 | air | patent surface 8 |
| 9 | sphere | -799.568 | -266.233 | mirror | concave mirror, patent surface 9 |
| 10 | sphere | -369.351 | -20 | 1.48295 | patent surface 10 |
| 11 | sphere | -236.577 | -491.46 | air | patent surface 11 |
| 12 | sphere | -216.826 | -35 | 1.53126 | patent surface 12 |
| 13 | sphere | -536.198 | -34.164 | air | patent surface 13 |
| 14 | sphere | -1123.93 | -15 | 1.48295 | patent surface 14 |
| 15 | sphere | -199.354 | -119.805 | air | patent surface 15 |
| 16 | sphere | 1488.012 | -21.214 | 1.53126 | patent surface 16 |
| 17 | sphere | 1000 | -880 | air | patent surface 17 |
| 18 | sphere | 1143.371 | 802.383 | mirror | concave mirror, patent surface 18 |
| 19 | sphere | 222.215 | 22.128 | 1.48295 | patent surface 19 |
| 20 | sphere | -929.491 | 0.5 | air | patent surface 20 |
| 21 | sphere | -1000 | 7.5 | 1.53126 | patent surface 21 |
| 22 | sphere | 1221.49 | 0.5 | air | patent surface 22 |
| 23 | sphere | 116.974 | 36.073 | 1.48295 | patent surface 23 |
| 24 | sphere | 1474.68 | 7.516 | air | patent surface 24 |
| 25 | sphere | -407.993 | 19.063 | 1.53126 | patent surface 25 |
| 26 | sphere | 852.73 | 0.782 | air | patent surface 26 |
| 27 | sphere | 1302.01 | 19.232 | 1.48295 | patent surface 27 |
| 28 | sphere | -376.27 | 0.5 | air | patent surface 28 |
| 29 | sphere | 145.377 | 45 | 1.53126 | patent surface 29 |
| 30 | sphere | 66.088 | 1.158 | air | patent surface 30 |
| 31 | sphere | 71.786 | 40 | 1.48295 | patent surface 31 |
| 32 | sphere | 2939.734 | 15.769 | air | patent surface 32 |
| 33 | sphere | infinity |  |  | image |

The number in the material column is the index at 217 nm. A mirror sends the light back into the
material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.25 |  | 0.001 | printed | text |
| bf | paraxial image from the last surface of the table |  | 15.769 | mm | 0.02 | printed | the last distance of the table |
| na_image | numerical aperture at the image | axis | 0.45 |  | 0.0045 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not name one. It says that the first lens group keeps the light telecentric.
  With the stop at surface 19 the middle rays reach the image nearly straight and the ring that is
  used stays sharp, so that is the best guess.
- Surface 15: the patent prints the distance -199.805. With -119.805 the magnification is 0.2500,
  the image lies at 15.78 mm (printed 15.769) and the light on the axis meets within 0.3 waves. As
  printed, the magnification is 0.262 and there are 55 waves. So -119.805 is used here.
- The light on the axis meets within 0.2 waves at the best focus, so the whole table is right.
- Field: a ring on one side of the axis. Its middle is 20 mm from the axis, on the wafer.
- The flat mirrors that turn the light are left out in the table of the patent too.
- The table was read by an AI from the text of the patent and traced before it was taken.
