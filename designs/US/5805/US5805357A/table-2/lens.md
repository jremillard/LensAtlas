# Lithography lens with a concave mirror, 193 nm, NA 0.6, example 2

- lens: US5805357A/table-2
- source: US5805357A
- example: Table 2, in text.md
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
- Stop: surface 39.
- Numerical aperture at the object 0.15.
- Field: image heights up to 15.
- Image: surface 56, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 555.994 | 20 | 1.560194 |  |
| 2 | sphere | 729.291 | 0.5 | air |  |
| 3 | sphere | 333.918 | 20 | 1.560194 |  |
| 4 | sphere | 985.568 | 0.5 | air |  |
| 5 | sphere | 330.373 | 22.384 | 1.560194 |  |
| 6 | sphere | -476.963 | 41.837 | air |  |
| 7 | sphere | -358.637 | 20 | 1.560194 |  |
| 8 | sphere | 199.211 | 21.596 | air |  |
| 9 | sphere | -244.073 | 20 | 1.560194 |  |
| 10 | sphere | 645.547 | 22.034 | air |  |
| 11 | sphere | -167.097 | 25.269 | 1.560194 |  |
| 12 | sphere | -702.581 | 18.292 | air |  |
| 13 | sphere | -196.727 | 23.587 | 1.560194 |  |
| 14 | sphere | -189.086 | 1.476 | air |  |
| 15 | sphere | -2889.795 | 38.06 | 1.560194 |  |
| 16 | sphere | -241.138 | 0.5 | air |  |
| 17 | sphere | 889.873 | 33.956 | 1.560194 |  |
| 18 | sphere | -486.862 | 115 | air |  |
| 19 | sphere | infinity | -115 | mirror | plane folding mirror |
| 20 | sphere | -683.956 | -20 | 1.560194 |  |
| 21 | sphere | -398.742 | -11.922 | air |  |
| 22 | sphere | -827.833 | -25.379 | 1.501375 |  |
| 23 | sphere | 965.222 | -70 | air |  |
| 24 | sphere | infinity | -100 | 1.560194 |  |
| 25 | sphere | infinity | 100 | mirror | 45 degree face |
| 26 | sphere | infinity | 2 | air |  |
| 27 | sphere | infinity | 12 | 1.560194 |  |
| 28 | sphere | infinity | 25.802 | air |  |
| 29 | sphere | -245.802 | 20 | 1.560194 |  |
| 30 | sphere | -789.602 | 3.853 | air |  |
| 31 | sphere | -621.462 | -3.853 | mirror | concave mirror |
| 32 | sphere | -789.602 | -20 | 1.560194 |  |
| 33 | sphere | -245.802 | -25.802 | air |  |
| 34 | sphere | infinity | -12 | 1.560194 |  |
| 35 | sphere | infinity | -2 | air |  |
| 36 | sphere | infinity | -100 | 1.560194 |  |
| 37 | sphere | infinity | -100 | 1.560194 |  |
| 38 | sphere | infinity | -10 | air |  |
| 39 | sphere | infinity | -10 | air | stop |
| 40 | sphere | -247.504 | -43.599 | 1.501375 |  |
| 41 | sphere | 360.874 | -4.625 | air |  |
| 42 | sphere | 328.629 | -24.769 | 1.560194 |  |
| 43 | sphere | -537.148 | -4.554 | air |  |
| 44 | sphere | -400 | -35 | 1.501375 |  |
| 45 | sphere | 590.915 | -0.5 | air |  |
| 46 | sphere | -222.033 | -25 | 1.501375 |  |
| 47 | sphere | -1399.535 | -0.5 | air |  |
| 48 | sphere | -151.374 | -25.173 | 1.501375 |  |
| 49 | sphere | -523.965 | -10.596 | air |  |
| 50 | sphere | 799.139 | -44.009 | 1.560194 |  |
| 51 | sphere | -217.225 | -2.5 | air |  |
| 52 | sphere | -244.374 | -31.923 | 1.560194 |  |
| 53 | sphere | 3319.649 | -0.5 | air |  |
| 54 | sphere | -200.174 | -45 | 1.560194 |  |
| 55 | sphere | 13505.786 | -17 | air |  |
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
- With NA 0.6 the path difference on the axis is 0.033 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
