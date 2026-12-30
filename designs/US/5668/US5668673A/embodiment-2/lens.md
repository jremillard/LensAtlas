# Catadioptric lithography lens, 4 times smaller, NA 0.4

- lens: US5668673A/embodiment-2
- source: US5668673A
- example: Embodiment 2, Table 2, in text.md
- type: lithography, mirrors and lenses
- elements: 12
- surfaces: sphere, mirror
- materials: one glass, not named
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.4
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

- Object at a distance of 112.472 from surface 1.
- Stop: not given in the text. Use surface 10. No expected value depends on it.
- Numerical aperture at the object 0.1.
- Field: image heights up to 25.
- Image: surface 27, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 977.575 | 30 | 1.5 | patent surface 1 |
| 2 | sphere | -1030.934 | 15 | air | patent surface 2 |
| 3 | sphere | -1446.147 | 20 | 1.5 | patent surface 3 |
| 4 | sphere | -1878.184 | 0.5 | air | patent surface 4 |
| 5 | sphere | 316.624 | 30 | 1.5 | patent surface 5 |
| 6 | sphere | 289.149 | 613.035 | air | patent surface 6 |
| 7 | sphere | -407.188 | 20 | 1.5 | patent surface 7 |
| 8 | sphere | -469.137 | 226.192 | air | patent surface 8 |
| 9 | sphere | -692.557 | -226.192 | mirror | concave mirror, patent surface 9 |
| 10 | sphere | -469.137 | -20 | 1.5 | patent surface 10 |
| 11 | sphere | -407.188 | -182.064 | air | patent surface 11 |
| 12 | sphere | -6117.578 | -20 | 1.5 | patent surface 12 |
| 13 | sphere | 3775.716 | -0.5 | air | patent surface 13 |
| 14 | sphere | -136.376 | -71.12 | 1.5 | patent surface 14 |
| 15 | sphere | 881.988 | -212.075 | air | patent surface 15 |
| 16 | sphere | 2473.277 | -20 | 1.5 | patent surface 16 |
| 17 | sphere | -44915.848 | -371.392 | air | patent surface 17 |
| 18 | sphere | 608 | 371.392 | mirror | concave mirror, patent surface 18 |
| 19 | sphere | -44915.848 | 20 | 1.5 | patent surface 19 |
| 20 | sphere | 2473.277 | 125.565 | air | patent surface 20 |
| 21 | sphere | 254.431 | 17 | 1.5 | patent surface 21 |
| 22 | sphere | 452.4 | 0.01 | air | patent surface 22 |
| 23 | sphere | 94.027 | 46.97 | 1.5 | patent surface 23 |
| 24 | sphere | 69.588 | 5 | air | patent surface 24 |
| 25 | sphere | 76.436 | 51.6 | 1.5 | patent surface 25 |
| 26 | sphere | 458.225 | 11.117 | air | patent surface 26 |
| 27 | sphere | infinity |  |  | image |

The number in the material column is the index. A mirror sends the light back into the material in
front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.25 |  | 0.001 | printed | text |
| bf | paraxial image from the last surface of the table |  | 11.117 | mm | 0.02 | printed | the last distance of the table |
| na_image | numerical aperture at the image | axis | 0.4 |  | 0.004 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not name one. It says that the first lens group keeps the light telecentric.
  With the stop at surface 10 the middle rays reach the image nearly straight and the ring that is
  used stays sharp, so that is the best guess.
- The light on the axis meets within 1.2 waves at the best focus.
- Field: a ring on one side of the axis. Its middle is 25 mm from the axis. That is taken as the
  height on the wafer.
- The flat mirrors that turn the light are left out in the table of the patent too.
- The patent prints the index with only three decimals and does not name the glass or the wavelength
  of this example. 248 nm is taken from the other examples and changes nothing in the calculation.
- The table was read by an AI from the text of the patent and traced before it was taken.
