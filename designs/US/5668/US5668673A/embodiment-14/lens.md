# Catadioptric lithography lens for 217 nm, 4 times smaller, NA 0.45

- lens: US5668673A/embodiment-14
- source: US5668673A
- example: Embodiment 14, Table 14, in text.md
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

- Object at a distance of 326.189 from surface 1.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Numerical aperture at the object 0.1125.
- Field: image heights up to 20.
- Image: surface 37, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 40 | 1.53126 | patent surface 1 |
| 2 | sphere | -509.905 | 0.5 | air | patent surface 2 |
| 3 | sphere | 290.348 | 57.79 | 1.53126 | patent surface 3 |
| 4 | sphere | -302.026 | 1.115 | air | patent surface 4 |
| 5 | sphere | -297.387 | 15 | 1.53126 | patent surface 5 |
| 6 | sphere | 291.877 | 584.373 | air | patent surface 6 |
| 7 | sphere | 900 | 30 | 1.53126 | patent surface 7 |
| 8 | sphere | infinity | 50 | air | patent surface 8 |
| 9 | sphere | -225.015 | 20 | 1.53126 | patent surface 9 |
| 10 | sphere | -550.38 | 155.364 | air | patent surface 10 |
| 11 | sphere | -714.562 | -155.364 | mirror | concave mirror, patent surface 11 |
| 12 | sphere | -550.38 | -20 | 1.53126 | patent surface 12 |
| 13 | sphere | -225.015 | -50 | air | patent surface 13 |
| 14 | sphere | infinity | -30 | 1.53126 | patent surface 14 |
| 15 | sphere | 900 | -481.784 | air | patent surface 15 |
| 16 | sphere | -257.121 | -35 | 1.48295 | patent surface 16 |
| 17 | sphere | -306.348 | -34.164 | air | patent surface 17 |
| 18 | sphere | -238.821 | -15 | 1.53126 | patent surface 18 |
| 19 | sphere | -202.203 | -24.613 | air | patent surface 19 |
| 20 | sphere | -94514.655 | -14.817 | 1.53126 | patent surface 20 |
| 21 | sphere | 1000 | -965.156 | air | patent surface 21 |
| 22 | sphere | 1192.217 | 780.5 | mirror | concave mirror, patent surface 22 |
| 23 | sphere | 239.014 | 13.881 | 1.48295 | patent surface 23 |
| 24 | sphere | 701.943 | 14.547 | air | patent surface 24 |
| 25 | sphere | -221.419 | 40 | 1.48295 | patent surface 25 |
| 26 | sphere | -252.472 | 0.5 | air | patent surface 26 |
| 27 | sphere | 138.449 | 40.079 | 1.48295 | patent surface 27 |
| 28 | sphere | -253.108 | 0.5 | air | patent surface 28 |
| 29 | sphere | -249.34 | 21.997 | 1.53126 | patent surface 29 |
| 30 | sphere | 313.176 | 0.499 | air | patent surface 30 |
| 31 | sphere | 335.839 | 13.623 | 1.48295 | patent surface 31 |
| 32 | sphere | 22383.397 | 0.5 | air | patent surface 32 |
| 33 | sphere | 94.117 | 45 | 1.53126 | patent surface 33 |
| 34 | sphere | 63.412 | 4.289 | air | patent surface 34 |
| 35 | sphere | 79.601 | 40 | 1.48295 | patent surface 35 |
| 36 | sphere | 775.688 | 26.439 | air | patent surface 36 |
| 37 | sphere | infinity |  |  | image |

The number in the material column is the index at 217 nm. A mirror sends the light back into the
material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.25 |  | 0.001 | printed | text |
| bf | paraxial image from the last surface of the table |  | 26.439 | mm | 0.032 | printed | the last distance of the table |
| na_image | numerical aperture at the image | axis | 0.45 |  | 0.0045 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: even with the best place for the stop the blur grows from 15 um on the axis to over
  100 um in the ring that is used. No single misprint was found that explains it.
- Stop: the text does not name one. It says that the first lens group keeps the light telecentric.
  With the stop at surface 7 the middle rays reach the image nearly straight and the ring that is
  used stays sharp, so that is the best guess.
- Surface 22: the patent prints the distance 800.5. With 780.5 the magnification is 0.2501, the
  image lies at 26.46 mm (printed 26.439) and the light on the axis meets within 0.5 waves. As
  printed, there are 7 waves and the magnification is 0.254. So 780.5 is used here. It is a guess
  that fits, not a printed number.
- The light on the axis meets within 0.4 waves at the best focus.
- Field: a ring on one side of the axis. Its middle is 20 mm from the axis, on the wafer.
- The flat mirrors that turn the light are left out in the table of the patent too.
- The table was read by an AI from the text of the patent and traced before it was taken.
