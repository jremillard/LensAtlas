# Catadioptric lithography lens, 4 times smaller, NA 0.4

- lens: US5668673A/embodiment-1
- source: US5668673A
- example: Embodiment 1, Table 1, in text.md
- type: lithography, mirrors and lenses
- elements: 10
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

- Object at a distance of 47.063 from surface 1.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Numerical aperture at the object 0.1.
- Field: image heights up to 25.
- Image: surface 21, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 677.873 | 25 | 1.5 | patent surface 1 |
| 2 | sphere | -988.28 | 22.657 | air | patent surface 2 |
| 3 | sphere | 591.515 | 25.02 | 1.5 | patent surface 3 |
| 4 | sphere | 288.196 | 990 | air | patent surface 4 |
| 5 | sphere | -744.372 | -479.502 | mirror | concave mirror, patent surface 5 |
| 6 | sphere | -131.046 | -12.701 | 1.5 | patent surface 6 |
| 7 | sphere | -83.678 | -3 | air | patent surface 7 |
| 8 | sphere | -88.873 | -53.909 | 1.5 | patent surface 8 |
| 9 | sphere | 742.557 | -250.755 | air | patent surface 9 |
| 10 | sphere | 2588.139 | -20 | 1.5 | patent surface 10 |
| 11 | sphere | 24840.89 | -376.15 | air | patent surface 11 |
| 12 | sphere | 681.247 | 376.15 | mirror | concave mirror, patent surface 12 |
| 13 | sphere | 24840.89 | 20 | 1.5 | patent surface 13 |
| 14 | sphere | 2588.139 | 203.875 | air | patent surface 14 |
| 15 | sphere | 277.553 | 16.5 | 1.5 | patent surface 15 |
| 16 | sphere | 621.605 | 0.05 | air | patent surface 16 |
| 17 | sphere | 103.075 | 61.334 | 1.5 | patent surface 17 |
| 18 | sphere | 74.101 | 5 | air | patent surface 18 |
| 19 | sphere | 81.631 | 54.747 | 1.5 | patent surface 19 |
| 20 | sphere | 461.143 | 9.946 | air | patent surface 20 |
| 21 | sphere | infinity |  |  | image |

The number in the material column is the index. A mirror sends the light back into the material in
front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.25 |  | 0.001 | printed | text |
| bf | paraxial image from the last surface of the table |  | 9.946 | mm | 0.02 | printed | the last distance of the table |
| na_image | numerical aperture at the image | axis | 0.4 |  | 0.004 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not name one. It says that the first lens group keeps the light telecentric.
  With the stop at surface 13 the middle rays reach the image nearly straight and the ring that is
  used stays sharp, so that is the best guess.
- Surfaces 11 and 13 (the same surface): the patent prints the radius -24840.89 both times. With
  +24840.89 the image lies at the printed 9.946 mm and the light on the axis meets within 0.7 waves.
  As printed, the image is 2.8 mm away and there are 7 waves. So the sign is corrected here.
- The light on the axis meets within 0.6 waves at the best focus.
- Field: a ring on one side of the axis. Its middle is 25 mm from the axis. That is taken as the
  height on the wafer.
- The flat mirrors that turn the light are left out in the table of the patent too.
- The patent prints the index with only three decimals and does not name the glass or the wavelength
  of this example. 248 nm is taken from the other examples and changes nothing in the calculation.
- The table was read by an AI from the text of the patent and traced before it was taken.
