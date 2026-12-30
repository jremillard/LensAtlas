# Catadioptric lithography lens, 4 times smaller, NA 0.45

- lens: US5668673A/embodiment-3
- source: US5668673A
- example: Embodiment 3, Table 3, in text.md
- type: lithography, mirrors and lenses
- elements: 16
- surfaces: sphere, mirror
- materials: one glass, not named
- configurations: 1
- object: finite
- magnification: 0.25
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
- The material column gives the index as printed, with three decimals. The patent does not name the
  wavelength.

## System

- Object at a distance of 179.407 from surface 1.
- Stop: not given in the text. Use surface 9. No expected value depends on it.
- Numerical aperture at the object 0.1125.
- Field: image heights up to 25.
- Image: surface 33, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 3465.978 | 30 | 1.501 | patent surface 1 |
| 2 | sphere | -528.018 | 0.1 | air | patent surface 2 |
| 3 | sphere | 261.503 | 31.759 | 1.501 | patent surface 3 |
| 4 | sphere | 390 | 316.878 | air | patent surface 4 |
| 5 | sphere | -354.698 | 17 | 1.501 | patent surface 5 |
| 6 | sphere | 255.219 | 11.599 | air | patent surface 6 |
| 7 | sphere | 1186.851 | 25.883 | 1.501 | patent surface 7 |
| 8 | sphere | -281.461 | 580.467 | air | patent surface 8 |
| 9 | sphere | -766.948 | -589.21 | mirror | concave mirror, patent surface 9 |
| 10 | sphere | 243.085 | -14 | 1.501 | patent surface 10 |
| 11 | sphere | 3114.038 | -50.454 | air | patent surface 11 |
| 12 | sphere | -3513.309 | -22 | 1.501 | patent surface 12 |
| 13 | sphere | 253.255 | -8.618 | air | patent surface 13 |
| 14 | sphere | 169.996 | -20 | 1.501 | patent surface 14 |
| 15 | sphere | 230.045 | -270.073 | air | patent surface 15 |
| 16 | sphere | 642.51 | -23 | 1.501 | patent surface 16 |
| 17 | sphere | 1268.362 | -277.914 | air | patent surface 17 |
| 18 | sphere | 659.079 | 277.914 | mirror | concave mirror, patent surface 18 |
| 19 | sphere | 1268.362 | 23 | 1.501 | patent surface 19 |
| 20 | sphere | 642.51 | 208.073 | air | patent surface 20 |
| 21 | sphere | 340.589 | 16.5 | 1.501 | patent surface 21 |
| 22 | sphere | -716.211 | 0.5 | air | patent surface 22 |
| 23 | sphere | 150.058 | 26 | 1.501 | patent surface 23 |
| 24 | sphere | -323.551 | 1.32 | air | patent surface 24 |
| 25 | sphere | -261.398 | 9 | 1.501 | patent surface 25 |
| 26 | sphere | 209.855 | 0.5 | air | patent surface 26 |
| 27 | sphere | 108.115 | 34.184 | 1.501 | patent surface 27 |
| 28 | sphere | -724.878 | 0.5 | air | patent surface 28 |
| 29 | sphere | 469.777 | 9 | 1.501 | patent surface 29 |
| 30 | sphere | 70.411 | 1.4 | air | patent surface 30 |
| 31 | sphere | 77.096 | 34.266 | 1.501 | patent surface 31 |
| 32 | sphere | -720 | 15.1 | air | patent surface 32 |
| 33 | sphere | infinity |  |  | image |

The number in the material column is the index. A mirror sends the light back into the material in
front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.25 |  | 0.001 | printed | text |
| bf | paraxial image from the last surface of the table |  | 15.1 | mm | 0.02 | printed | the last distance of the table |
| na_image | numerical aperture at the image | axis | 0.45 |  | 0.0045 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not name one. It says that the first lens group keeps the light telecentric.
  With the stop at surface 9 the middle rays reach the image nearly straight and the ring that is
  used stays sharp, so that is the best guess.
- Surface 22: the patent prints the distance 20.5. With 0.5 the magnification is 0.2501, the image
  lies at 15.109 mm (printed 15.1) and the light on the axis meets within 0.1 waves. As printed, the
  magnification is 0.268 and there are 54 waves. So 0.5 is used here.
- The light on the axis meets within less than 0.1 waves at the best focus, so the whole table is
  right.
- Field: a ring on one side of the axis. Its middle is 25 mm from the axis. That is taken as the
  height on the wafer.
- The flat mirrors that turn the light are left out in the table of the patent too.
- The patent prints the index with only three decimals and does not name the glass or the wavelength
  of this example. 248 nm is taken from the other examples and changes nothing in the calculation.
- The table was read by an AI from the text of the patent and traced before it was taken.
