# Lithography lens with a mirror, 193 nm, NA 0.7, table 1

- lens: US6496306B1/table-1
- source: US6496306B1
- example: Table 1, in text.md
- type: lithography, mirrors and lenses
- elements: 30
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.7
- wavelength_um: 0.1933
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 193 nm, by Zeiss, from the patent
"Catadioptric optical system and exposure apparatus having the same". A group of lenses with a
concave mirror corrects the color.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 193.3 nm, the wavelength of the lens.

## System

- Object at a distance of 40 from surface 1.
- Stop: surface 46.
- Numerical aperture at the object 0.175.
- Field: image heights up to 13.8.
- Image: surface 59, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 433.823 | 20 | 1.560289 |  |
| 2 | sphere | infinity | 362.798 | air |  |
| 3 | sphere | 371.257 | 25 | 1.560289 |  |
| 4 | sphere | 855.824 | 216.212 | air |  |
| 5 | sphere | -242.813 | 15 | 1.560289 |  |
| 6 | sphere | -957.702 | 29.987 | air |  |
| 7 | sphere | -191.563 | 15 | 1.560289 |  |
| 8 | sphere | -420.744 | 12 | air |  |
| 9 | sphere | -267.741 | -12 | mirror | mirror |
| 10 | sphere | -420.744 | -15 | 1.560289 |  |
| 11 | sphere | -191.563 | -29.987 | air |  |
| 12 | sphere | -957.702 | -15 | 1.560289 |  |
| 13 | sphere | -242.813 | -216.212 | air |  |
| 14 | sphere | 855.824 | -25 | 1.560289 |  |
| 15 | sphere | 371.257 | -281.798 | air |  |
| 16 | sphere | infinity | 141.534 | mirror | plane mirror |
| 17 | sphere | 341.605 | 45 | 1.560289 |  |
| 18 | sphere | -302.39 | 0.266 | air |  |
| 19 | sphere | -314.725 | 15 | 1.560289 |  |
| 20 | sphere | -535.921 | 21.847 | air |  |
| 21 | sphere | -293.712 | 15 | 1.560289 |  |
| 22 | sphere | 242.074 | 2.808 | air |  |
| 23 | sphere | 253.649 | 50 | 1.560289 |  |
| 24 | sphere | -418.716 | 1 | air |  |
| 25 | sphere | 387.621 | 32 | 1.560289 |  |
| 26 | sphere | infinity | 23.536 | air |  |
| 27 | sphere | 338.439 | 20 | 1.560289 |  |
| 28 | sphere | 180.073 | 56.252 | air |  |
| 29 | sphere | -200.452 | 17 | 1.560289 |  |
| 30 | sphere | -406.872 | 1 | air |  |
| 31 | sphere | 830.485 | 35 | 1.560289 |  |
| 32 | sphere | -406.246 | 137.396 | air |  |
| 33 | sphere | 564.466 | 32 | 1.560289 |  |
| 34 | sphere | -1292.8 | 1 | air |  |
| 35 | sphere | 288.764 | 22 | 1.560289 |  |
| 36 | sphere | 169.297 | 57.016 | air |  |
| 37 | sphere | -189.642 | 28.572 | 1.560289 |  |
| 38 | sphere | -398.135 | 81.777 | air |  |
| 39 | sphere | -476.268 | 32 | 1.560289 |  |
| 40 | sphere | -238.618 | 1 | air |  |
| 41 | sphere | 505.664 | 17 | 1.560289 |  |
| 42 | sphere | 259.77 | 13.056 | air |  |
| 43 | sphere | 455.636 | 38 | 1.560289 |  |
| 44 | sphere | -469.418 | 1 | air |  |
| 45 | sphere | 236.178 | 15 | 1.560289 |  |
| 46 | sphere | 145.03 | 2.543 | air | stop |
| 47 | sphere | 149.636 | 45 | 1.560289 |  |
| 48 | sphere | 1347.2 | 1 | air |  |
| 49 | sphere | 138.086 | 29 | 1.560289 |  |
| 50 | sphere | 273.919 | 16.837 | air |  |
| 51 | sphere | -2450.8 | 36.643 | 1.560289 |  |
| 52 | sphere | 114.868 | 12.598 | air |  |
| 53 | sphere | 183.269 | 33 | 1.560289 |  |
| 54 | sphere | -427.093 | 0.1 | air |  |
| 55 | sphere | 119.177 | 56.567 | 1.560289 |  |
| 56 | sphere | 352.582 | 0.1 | air |  |
| 57 | sphere | 176.817 | 42.544 | 1.560289 |  |
| 58 | sphere | -263.402 | 15 | air |  |
| 59 | sphere | infinity |  |  | image |

The number in the material column is the index at 193.3 nm. A mirror sends the light back into the
material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.7. The one at the object is
  calculated with the magnification.
- Index: not printed. 1.560289 for quartz glass and 1.501436 for calcium fluoride at 193.3 nm are
  used.
- Field: a slit of 26 x 9 mm at the image.
- Straight drawing: the patent folds the light with a flat mirror. The table is drawn straight, and
  lenses before the concave mirror are listed twice because the light passes them twice.
- With NA 0.7 the path difference on the axis is 0.058 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
