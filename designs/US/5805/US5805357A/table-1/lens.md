# Lithography lens with a concave mirror, 193 nm, NA 0.6, example 1

- lens: US5805357A/table-1
- source: US5805357A
- example: Table 1, in text.md
- type: lithography, mirrors and lenses
- elements: 28
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- wavelength_um: 0.1934
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 193 nm, by Nikon, from the patent
"Catadioptric system for photolithography". The light makes a picture in between, is folded by a
plane mirror and goes twice through a beam splitter cube with a concave mirror.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 193.4 nm, the wavelength of the lens.

## System

- Object at a distance of 70 from surface 1.
- Stop: surface 37.
- Numerical aperture at the object 0.15.
- Field: image heights up to 15.
- Image: surface 54, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 341.2 | 20 | 1.560194 |  |
| 2 | sphere | -1091.965 | 0.5 | air |  |
| 3 | sphere | 265.607 | 22.88 | 1.560194 |  |
| 4 | sphere | -574.035 | 1.392 | air |  |
| 5 | sphere | -13337.789 | 20 | 1.560194 |  |
| 6 | sphere | 332.064 | 35.916 | air |  |
| 7 | sphere | -275.075 | 20 | 1.560194 |  |
| 8 | sphere | 206.41 | 19.511 | air |  |
| 9 | sphere | -271.275 | 20 | 1.560194 |  |
| 10 | sphere | 1139.57 | 22.244 | air |  |
| 11 | sphere | -147.673 | 23.783 | 1.560194 |  |
| 12 | sphere | -821.846 | 18.163 | air |  |
| 13 | sphere | -280.185 | 24.133 | 1.560194 |  |
| 14 | sphere | -202.276 | 0.5 | air |  |
| 15 | sphere | 69284.072 | 41.298 | 1.501375 |  |
| 16 | sphere | -230.221 | 0.5 | air |  |
| 17 | sphere | 2305.962 | 34.012 | 1.560194 |  |
| 18 | sphere | -377.993 | 120 | air |  |
| 19 | sphere | infinity | -120 | mirror | plane folding mirror |
| 20 | sphere | 14475.428 | -25 | 1.560194 |  |
| 21 | sphere | 1059.011 | -70 | air |  |
| 22 | sphere | infinity | -100 | 1.560194 |  |
| 23 | sphere | infinity | 100 | mirror | 45 degree face |
| 24 | sphere | infinity | 2 | air |  |
| 25 | sphere | infinity | 12 | 1.560194 |  |
| 26 | sphere | infinity | 25.28 | air |  |
| 27 | sphere | -247.692 | 20 | 1.560194 |  |
| 28 | sphere | -759.263 | 4.155 | air |  |
| 29 | sphere | -587.489 | -4.155 | mirror | concave mirror |
| 30 | sphere | -759.263 | -20 | 1.560194 |  |
| 31 | sphere | -247.692 | -25.28 | air |  |
| 32 | sphere | infinity | -12 | 1.560194 |  |
| 33 | sphere | infinity | -2 | air |  |
| 34 | sphere | infinity | -100 | 1.560194 |  |
| 35 | sphere | infinity | -100 | 1.560194 |  |
| 36 | sphere | infinity | -10 | air |  |
| 37 | sphere | infinity | -17.527 | air | stop |
| 38 | sphere | -195.435 | -36.117 | 1.501375 |  |
| 39 | sphere | 988.951 | -6.087 | air |  |
| 40 | sphere | 479.971 | -21.208 | 1.560194 |  |
| 41 | sphere | -795.27 | -0.5 | air |  |
| 42 | sphere | -547.87 | -31.004 | 1.501375 |  |
| 43 | sphere | 629.85 | -0.5 | air |  |
| 44 | sphere | -192.633 | -25 | 1.501375 |  |
| 45 | sphere | -649.405 | -0.5 | air |  |
| 46 | sphere | -129.125 | -22.497 | 1.501375 |  |
| 47 | sphere | -316.689 | -11.395 | air |  |
| 48 | sphere | 910.042 | -24.583 | 1.560194 |  |
| 49 | sphere | -85.152 | -1.877 | air |  |
| 50 | sphere | -86.103 | -31.27 | 1.501375 |  |
| 51 | sphere | -1752.508 | -0.5 | air |  |
| 52 | sphere | -145.029 | -45 | 1.560194 |  |
| 53 | sphere | 2827.09 | -17 | air |  |
| 54 | sphere | infinity |  |  | image |

The number in the material column is the index at 193.4 nm. A mirror sends the light back into the
material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.6. The one at the object is
  calculated with the magnification.
- Misprints: the patent prints the radius of surface 1 as 314.200 and the thickness of surface 40 as
  21.208. With 341.200 and -21.208 the printed magnification and image distance follow. These are
  used.
- Straight drawing: the patent folds the light with a plane mirror and a beam splitter cube. The
  table is drawn straight, without the 45 degree angles.
- Field: 15 mm is the largest image height of the aberration plots.
- With this correction the path difference on the axis at NA 0.6 is 0.028 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
