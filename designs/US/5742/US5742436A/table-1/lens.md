# Lithography lens with a concave mirror, 248 nm, NA 0.7, table 1

- lens: US5742436A/table-1
- source: US5742436A
- example: Table 1, in text.md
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
- Stop: 17 behind surface 23, as printed in the patent.
- Numerical aperture at the object 0.175.
- Field: not given in the text.
- Image: surface 36, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -210.36 | 13.36 | 1.50834 |  |
| 2 | sphere | -510.81 | 1 | air |  |
| 3 | sphere | 360.18 | 16.63 | 1.50834 |  |
| 4 | sphere | -174.55 | 55.17 | air |  |
| 5 | sphere | infinity | 66 | air |  |
| 6 | sphere | -133.61 | 9.7 | 1.50834 |  |
| 7 | sphere | 274.4 | 85.1 | air |  |
| 8 | sphere | 2016.25 | 41.88 | 1.50834 |  |
| 9 | sphere | -173.29 | 1.04 | air |  |
| 10 | sphere | infinity | 15.6 | 1.50834 |  |
| 11 | sphere | 251.7 | 14.8 | air |  |
| 12 | sphere | 1004.4 | 28.71 | 1.50834 |  |
| 13 | sphere | -282.11 | 1.01 | air |  |
| 14 | sphere | infinity | 95.5 | 1.50834 |  |
| 15 | sphere | infinity | -95.5 | mirror | 45 degree face |
| 16 | sphere | infinity | -18.47 | air |  |
| 17 | sphere | 280.11 | -16.14 | 1.50834 |  |
| 18 | sphere | -1577.8 | -16.1 | air |  |
| 19 | sphere | 455.9 | 16.1 | mirror | concave mirror |
| 20 | sphere | -1578 | 16.14 | 1.50834 |  |
| 21 | sphere | 280.11 | 18.47 | air |  |
| 22 | sphere | infinity | 191 | 1.50834 |  |
| 23 | sphere | infinity | 16.08 | air |  |
| 24 | sphere | 269.14 | 26.98 | 1.50834 |  |
| 25 | sphere | 12084 | 44.08 | air |  |
| 26 | sphere | 360.03 | 40.86 | 1.50834 |  |
| 27 | sphere | -596.96 | 1.01 | air |  |
| 28 | sphere | 208.82 | 26.7 | 1.50834 |  |
| 29 | sphere | -2124.5 | 7.08 | air |  |
| 30 | sphere | -436.19 | 24.52 | 1.50834 |  |
| 31 | sphere | 1966.2 | 1.01 | air |  |
| 32 | sphere | 72.921 | 35.53 | 1.50834 |  |
| 33 | sphere | 51.743 | 9.02 | air |  |
| 34 | sphere | 64.826 | 59.68 | 1.50834 |  |
| 35 | sphere | 2727 | 6.36 | air |  |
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

- Stop: the text puts the diaphragm 17 mm behind the beam splitter, on the side of the wafer. The
  vertex of the next lens stands a little through it, 16.08 mm behind the beam splitter.
- Aperture: the patent gives the numerical aperture at the image, 0.7. The one at the object is
  calculated with the magnification.
- Misprint: the patent prints 350.03 for the radius of surface 26. With 360.03 the printed
  magnification and image distance follow. 360.03 is used.
- Straight drawing: the patent folds the light with a beam splitter cube. The table is drawn
  straight, so its 45 degree face is a plane mirror row without the angle.
- With this correction the path difference on the axis at NA 0.7 is 0.38 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
