# Lithography lens with a concave mirror, 193 nm, NA 0.6, example 3

- lens: US5805357A/table-3
- source: US5805357A
- example: Table 3, in text.md
- type: lithography, mirrors and lenses
- elements: 29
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
- Image: surface 56, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -497.618 | 20 | 1.560194 |  |
| 2 | sphere | -875.94 | 0.5 | air |  |
| 3 | sphere | 337.655 | 20 | 1.560194 |  |
| 4 | sphere | -950.51 | 0.5 | air |  |
| 5 | sphere | 279.194 | 20.715 | 1.560194 |  |
| 6 | sphere | -1596.131 | 50.228 | air |  |
| 7 | sphere | -442.564 | 20 | 1.560194 |  |
| 8 | sphere | 182.303 | 21.885 | air |  |
| 9 | sphere | -267.157 | 20 | 1.560194 |  |
| 10 | sphere | 490.095 | 24.76 | air |  |
| 11 | sphere | -152.766 | 25.567 | 1.560194 |  |
| 12 | sphere | -929.646 | 18.053 | air |  |
| 13 | sphere | -251.508 | 24.406 | 1.560194 |  |
| 14 | sphere | -200.005 | 0.5 | air |  |
| 15 | sphere | 13855.562 | 39.787 | 1.501375 |  |
| 16 | sphere | -241.464 | 0.5 | air |  |
| 17 | sphere | 1728.652 | 35.323 | 1.560194 |  |
| 18 | sphere | -375.728 | 115 | air |  |
| 19 | sphere | infinity | -115 | mirror | plane folding mirror |
| 20 | sphere | -3357.182 | -30 | 1.560194 |  |
| 21 | sphere | 2081.751 | -70 | air |  |
| 22 | sphere | infinity | -100 | 1.560194 |  |
| 23 | sphere | infinity | 100 | mirror | 45 degree face |
| 24 | sphere | infinity | 2 | air |  |
| 25 | sphere | infinity | 12 | 1.560194 |  |
| 26 | sphere | infinity | 25.653 | air |  |
| 27 | sphere | -247.315 | 20 | 1.560194 |  |
| 28 | sphere | -806.848 | 4.137 | air |  |
| 29 | sphere | -615.891 | -4.137 | mirror | concave mirror |
| 30 | sphere | -806.848 | -20 | 1.560194 |  |
| 31 | sphere | -247.315 | -25.653 | air |  |
| 32 | sphere | infinity | -12 | 1.560194 |  |
| 33 | sphere | infinity | -2 | air |  |
| 34 | sphere | infinity | -100 | 1.560194 |  |
| 35 | sphere | infinity | -100 | 1.560194 |  |
| 36 | sphere | infinity | -10 | air |  |
| 37 | sphere | infinity | -10 | air | stop |
| 38 | sphere | infinity | -12 | 1.560194 |  |
| 39 | sphere | infinity | -0.5 | air |  |
| 40 | sphere | -216.191 | -43.772 | 1.501375 |  |
| 41 | sphere | 460.928 | -2.467 | air |  |
| 42 | sphere | 420.85 | -23.112 | 1.560194 |  |
| 43 | sphere | -888.877 | -0.5 | air |  |
| 44 | sphere | -396.225 | -35 | 1.501375 |  |
| 45 | sphere | 1739.264 | -0.5 | air |  |
| 46 | sphere | -204.053 | -25 | 1.501375 |  |
| 47 | sphere | -679.139 | -0.5 | air |  |
| 48 | sphere | -144.496 | -23.801 | 1.501375 |  |
| 49 | sphere | -404.349 | -10.7 | air |  |
| 50 | sphere | 1098.048 | -45 | 1.560194 |  |
| 51 | sphere | -74.633 | -1.798 | air |  |
| 52 | sphere | -75.091 | -25.467 | 1.501375 |  |
| 53 | sphere | -766.11 | -0.5 | air |  |
| 54 | sphere | -138.815 | -45 | 1.560194 |  |
| 55 | sphere | 4034.485 | -17 | air |  |
| 56 | sphere | infinity |  |  | image |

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
- Straight drawing: the patent folds the light with a plane mirror and a beam splitter cube. The
  table is drawn straight, without the 45 degree angles.
- Field: 15 mm is the largest image height of the aberration plots.
- With NA 0.6 the path difference on the axis is 0.027 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
