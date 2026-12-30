# Lithography lens with a concave mirror, 248 nm, NA 0.7, table 2

- lens: US5742436A/table-2
- source: US5742436A
- example: Table 2, in text.md
- type: lithography, mirrors and lenses
- elements: 18
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.7
- wavelength_um: 0.24838
- reading: AI

## Description

A reduction lens for wafer steppers with ultraviolet light of 248 nm, by Carl Zeiss, from the patent
"Maximum aperture catadioptric reduction objective for microlithography". A beam splitter sends the
light to a concave mirror and lets it through on the way back. All lenses are of quartz.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 248.4 nm, the wavelength of the lens.

## System

- Object at a distance of 46.25 from surface 1.
- Stop: 8 behind surface 25, as printed in the patent.
- Numerical aperture at the object 0.175.
- Field: not given in the text.
- Image: surface 36, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -208.3 | 11.38 | 1.50834 |  |
| 2 | sphere | -498.48 | 1 | air |  |
| 3 | sphere | 368.29 | 16.3 | 1.50834 |  |
| 4 | sphere | -173.64 | 55.82 | air |  |
| 5 | sphere | infinity | 66 | air |  |
| 6 | sphere | -127.78 | 9.7 | 1.50834 |  |
| 7 | sphere | 251.15 | 79.28 | air |  |
| 8 | sphere | 1891.95 | 38.73 | 1.50834 |  |
| 9 | sphere | -160.51 | 1.03 | air |  |
| 10 | sphere | -2818.18 | 15.49 | 1.50834 |  |
| 11 | sphere | 263.13 | 13.96 | air |  |
| 12 | sphere | 997.93 | 29.3 | 1.50834 |  |
| 13 | sphere | -273.97 | 1 | air |  |
| 14 | sphere | infinity | 95.5 | 1.50834 |  |
| 15 | sphere | infinity | -95.5 | mirror | 45 degree face |
| 16 | sphere | infinity | -21.1 | air |  |
| 17 | sphere | 245.27 | -15.63 | 1.50834 |  |
| 18 | sphere | -3216.71 | -15.16 | air |  |
| 19 | sphere | 437.42 | 15.16 | mirror | concave mirror |
| 20 | sphere | -3216.71 | 15.63 | 1.50834 |  |
| 21 | sphere | 245.27 | 21.1 | air |  |
| 22 | sphere | infinity | 191 | 1.50834 |  |
| 23 | sphere | infinity | 1 | air |  |
| 24 | sphere | 278.04 | 24.57 | 1.50834 |  |
| 25 | sphere | 4615.58 | 63.39 | air |  |
| 26 | sphere | 262.26 | 40.81 | 1.50834 |  |
| 27 | sphere | -620.91 | 1.08 | air |  |
| 28 | sphere | 208.55 | 24.75 | 1.50834 |  |
| 29 | sphere | -2336.21 | 6.67 | air |  |
| 30 | sphere | -441.28 | 15.29 | 1.50834 |  |
| 31 | sphere | 1144.28 | 1.06 | air |  |
| 32 | sphere | 71.95 | 36.07 | 1.50834 |  |
| 33 | sphere | 50.36 | 13.64 | air |  |
| 34 | sphere | 60.47 | 53.85 | 1.50834 |  |
| 35 | sphere | 3672.41 | 6.34 | air |  |
| 36 | sphere | infinity |  |  | image |

The number in the material column is the index at 248.4 nm. A mirror sends the light back into the
material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts the diaphragm behind the first lens of the third group, 8 mm from the vertex
  of surface 25.
- Aperture: the patent gives the numerical aperture at the image, 0.7. The one at the object is
  calculated with the magnification.
- Straight drawing: the patent folds the light with a beam splitter cube. The table is drawn
  straight, so its 45 degree face is a plane mirror row without the angle.
- With NA 0.7 the path difference on the axis is 0.062 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
