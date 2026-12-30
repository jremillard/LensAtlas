# Lithography lens with a concave mirror, 193 nm, NA 0.55

- lens: US6101047A/table-1
- source: US6101047A
- example: Table 1, in text.md
- type: lithography, mirrors and lenses
- elements: 18
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.55
- wavelength_um: 0.1933
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 193 nm, by the Electronics and
Telecommunications Research Institute (Korea), from the patent "Catadioptric optical system for
lithography". A beam splitter cube with wave plates sends the light to a concave mirror and lets it
through on the way back. The last lens is
of calcium fluoride, all others are of quartz.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 193.3 nm, the wavelength of the lens.

## System

- Object at a distance of 23 from surface 1.
- Stop: not given in the text. Use surface 24. No expected value depends on it.
- Numerical aperture at the object 0.1375.
- Field: image heights up to 13.24.
- Image: surface 41, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 783.166 | 16 | 1.560294 |  |
| 2 | sphere | -515.921 | 37 | air |  |
| 3 | sphere | 352.768 | 18.6 | 1.560294 |  |
| 4 | sphere | -777.475 | 58.5 | air |  |
| 5 | sphere | 121.651 | 18 | 1.560294 |  |
| 6 | sphere | 251.178 | 8.8 | air |  |
| 7 | sphere | 409.772 | 8.2 | 1.560294 |  |
| 8 | sphere | 163.421 | 9 | air |  |
| 9 | sphere | 211.582 | 8.038 | 1.560294 |  |
| 10 | sphere | 111.743 | 204.7 | air |  |
| 11 | sphere | 784.023 | 9.5 | 1.560294 |  |
| 12 | sphere | 459.714 | 22.8 | air |  |
| 13 | sphere | -187.597 | 9 | 1.560294 |  |
| 14 | sphere | -289.859 | 0.5 | air |  |
| 15 | sphere | 412.963 | 15.1 | 1.560294 |  |
| 16 | sphere | 734.6 | 9.3 | air |  |
| 17 | sphere | infinity | 15.5 | 1.560294 |  |
| 18 | sphere | -440.338 | 5 | air |  |
| 19 | sphere | infinity | 75 | 1.560294 | beam splitter cube |
| 20 | sphere | infinity | -75 | mirror | 45 degree face |
| 21 | sphere | infinity | -2 | air |  |
| 22 | sphere | infinity | -6 | 1.560294 | quarter wave plate |
| 23 | sphere | infinity | -10.013 | air |  |
| 24 | sphere | 306.965 | 10.013 | mirror | concave mirror |
| 25 | sphere | infinity | 6 | 1.560294 | quarter wave plate again |
| 26 | sphere | infinity | 2 | air |  |
| 27 | sphere | infinity | 150 | 1.560294 | cube, straight through |
| 28 | sphere | infinity | 2 | air |  |
| 29 | sphere | infinity | 6 | 1.560294 | second wave plate |
| 30 | sphere | infinity | 2 | air |  |
| 31 | sphere | 105.5 | 11.95 | 1.560294 |  |
| 32 | sphere | 417.322 | 5.2 | air |  |
| 33 | sphere | -295.611 | 7.2 | 1.560294 |  |
| 34 | sphere | infinity | 2.242 | air |  |
| 35 | sphere | 353.817 | 17.033 | 1.560294 |  |
| 36 | sphere | -791.855 | 1.2 | air |  |
| 37 | sphere | 417.369 | 18 | 1.560294 |  |
| 38 | sphere | -787.124 | 2.1 | air |  |
| 39 | sphere | 252.726 | 12.4 | 1.5010724 |  |
| 40 | sphere | 702.015 | 6.205 | air |  |
| 41 | sphere | infinity |  |  | image |

The number in the material column is the index at 193.3 nm. A mirror sends the light back into the
material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not name one. The rays of a telecentric image cross the axis at the concave
  mirror, surface 24, and with the stop there the picture is sharp over the whole field.
- Aperture: the patent gives the numerical aperture at the image, 0.55. The one at the object is
  calculated with the magnification.
- Misprint: the patent prints -305.965 for the radius of the concave mirror. With 306.965 (the sign
  follows from the straight drawing) and the printed gap of 10.013 on both ways between wave plate
  and mirror, the printed magnification and image distance follow. 306.965 is used.
- Straight drawing: the patent folds the light with a beam splitter cube. The table is drawn
  straight, so its 45 degree face is a plane mirror row without the angle.
- Field: 26 mm x 5 mm on the wafer. Half the diagonal is 13.24 mm.
- With this correction the path difference on the axis at NA 0.55 is 0.06 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
