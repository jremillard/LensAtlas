# Lithography lens with a concave mirror, 193 nm, NA 0.65, example 1

- lens: US6208473B1/table-1
- source: US6208473B1
- example: Table 1, in text.md
- type: lithography, mirrors and lenses
- elements: 27
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.65
- wavelength_um: 0.1933
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 193 nm, by Nikon, from the patent
"Catadioptric projection lens". A plane mirror and a beam splitter cube send the light to a concave
mirror. Lenses of quartz and calcium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 193.3 nm, the wavelength of the lens.

## System

- Object at a distance of 50 from surface 1.
- Stop: surface 35.
- Numerical aperture at the object 0.1625.
- Field: not given in the text.
- Image: surface 52, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -188.0568 | 20 | 1.56033 |  |
| 2 | sphere | -281.5034 | 0.5 | air |  |
| 3 | sphere | 431.1247 | 21.392 | 1.56033 |  |
| 4 | sphere | -288.5924 | 6.668 | air |  |
| 5 | sphere | 236.2574 | 20 | 1.56033 |  |
| 6 | sphere | 1882.3987 | 36.559 | air |  |
| 7 | sphere | -357.7902 | 20 | 1.56033 |  |
| 8 | sphere | 167.6051 | 23.376 | air |  |
| 9 | sphere | -175.6436 | 20 | 1.50146 |  |
| 10 | sphere | -1470.567 | 12.623 | air |  |
| 11 | sphere | -186.9077 | 20 | 1.56033 |  |
| 12 | sphere | -1274.9545 | 23.974 | air |  |
| 13 | sphere | -286.1706 | 20 | 1.56033 |  |
| 14 | sphere | -211.37 | 0.5 | air |  |
| 15 | sphere | 701.0264 | 38.078 | 1.56033 |  |
| 16 | sphere | -261.5668 | 0.5 | air |  |
| 17 | sphere | -598.9669 | 20.647 | 1.56033 |  |
| 18 | sphere | -271.9048 | 5.943 | air |  |
| 19 | sphere | -230.3536 | 20 | 1.56033 |  |
| 20 | sphere | -404.2724 | 0.5 | air |  |
| 21 | sphere | -893.498 | 20 | 1.56033 |  |
| 22 | sphere | -524.1623 | 100 | air |  |
| 23 | sphere | infinity | -220 | mirror | plane mirror or 45 degree face |
| 24 | sphere | infinity | -115 | 1.56033 |  |
| 25 | sphere | infinity | 115 | mirror | plane mirror or 45 degree face |
| 26 | sphere | infinity | 42.59 | air |  |
| 27 | sphere | -205.0171 | 20 | 1.56033 |  |
| 28 | sphere | -362.2973 | 0.5 | air |  |
| 29 | sphere | -584.5154 | -0.5 | mirror | concave mirror |
| 30 | sphere | -362.2973 | -20 | 1.56033 |  |
| 31 | sphere | -205.0171 | -42.59 | air |  |
| 32 | sphere | infinity | -115 | 1.56033 |  |
| 33 | sphere | infinity | -115 | 1.56033 |  |
| 34 | sphere | infinity | -10 | air |  |
| 35 | sphere | infinity | -5 | air | stop |
| 36 | sphere | -214.1175 | -45 | 1.56033 |  |
| 37 | sphere | -1561.001 | -14.542 | air |  |
| 38 | sphere | 707.0832 | -35 | 1.56033 |  |
| 39 | sphere | -243.0109 | -7.154 | air |  |
| 40 | sphere | -344.7902 | -35 | 1.50146 |  |
| 41 | sphere | 472.9348 | -0.5 | air |  |
| 42 | sphere | -246.5665 | -35 | 1.50146 |  |
| 43 | sphere | 16237.247 | -21.872 | air |  |
| 44 | sphere | -115.5125 | -29.384 | 1.50146 |  |
| 45 | sphere | -1618.628 | -5.704 | air |  |
| 46 | sphere | 703.4519 | -20 | 1.56033 |  |
| 47 | sphere | -672.906 | -0.5 | air |  |
| 48 | sphere | -368.2245 | -40.35 | 1.56033 |  |
| 49 | sphere | 1073.8114 | -0.5 | air |  |
| 50 | sphere | -572.4918 | -20 | 1.56033 |  |
| 51 | sphere | -3000 | -17 | air |  |
| 52 | sphere | infinity |  |  | image |

The number in the material column is the index at 193.3 nm. A mirror sends the light back into the
material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.65. The one at the object is
  calculated with the magnification.
- Straight drawing: the patent folds the light with a beam splitter cube. The table is drawn
  straight, so its 45 degree face is a plane mirror row without the angle.
- Field: a slit of 25 mm x 6 mm is printed. The text does not make clear whether it is on the mask
  or on the wafer.
- With NA 0.65 the path difference on the axis is 0.027 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
