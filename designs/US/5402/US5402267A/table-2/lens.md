# Lithography lens with a concave mirror, 248 nm, NA 0.58, table 2

- lens: US5402267A/table-2
- source: US5402267A
- example: Table 2, in text.md
- type: lithography, mirrors and lenses
- elements: 15
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.58
- wavelength_um: 0.248
- reading: AI

## Description

A reduction lens for wafer steppers with ultraviolet light of 248 nm, by Carl Zeiss, from the patent
"Catadioptric reduction objective". A beam splitter cube sends the light to a concave mirror and
lets it through to the wafer on the way back.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 248 nm, the wavelength of the lens.

## System

- Object at a distance of 76.573 from surface 1.
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- Numerical aperture at the object 0.145.
- Field: image heights up to 15.
- Image: surface 29, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 655.39 | 25 | 1.50850 |  |
| 2 | sphere | -521.224 | 208.105 | air |  |
| 3 | sphere | 169.298 | 46 | 1.50850 |  |
| 4 | sphere | -390.848 | 4.045 | air |  |
| 5 | sphere | -1145.232 | 16 | 1.50850 |  |
| 6 | sphere | 154.665 | 58.096 | air |  |
| 7 | sphere | -121.813 | 14.5 | 1.50850 |  |
| 8 | sphere | -336.481 | 71.245 | air |  |
| 9 | sphere | 718.374 | 43 | 1.50850 |  |
| 10 | sphere | -174.236 | 20.956 | air |  |
| 11 | sphere | -147.053 | 16 | 1.50850 |  |
| 12 | sphere | -244.332 | 2 | air |  |
| 13 | sphere | infinity | 157 | 1.50850 |  |
| 14 | sphere | infinity | 12 | air |  |
| 15 | sphere | -314.137 | -12 | mirror |  |
| 16 | sphere | infinity | -78.725 | 1.50850 |  |
| 17 | sphere | infinity | 78.725 | mirror |  |
| 18 | sphere | infinity | 5.265 | air |  |
| 19 | sphere | -264.219 | 7.8 | 1.50850 |  |
| 20 | sphere | -432.367 | 0.5 | air |  |
| 21 | sphere | 115.928 | 11.1 | 1.50850 |  |
| 22 | sphere | 520.023 | 0.5 | air |  |
| 23 | sphere | 89.5 | 9.456 | 1.50850 |  |
| 24 | sphere | 152.687 | 0.788 | air |  |
| 25 | sphere | 90.92 | 13.426 | 1.50850 |  |
| 26 | sphere | 57.021 | 4.05 | air |  |
| 27 | sphere | 87.592 | 9.819 | 1.50850 |  |
| 28 | sphere | -3229.501 | 5 | air |  |
| 29 | sphere | infinity |  |  | image |

The number in the material column is the index at 248 nm. A mirror sends the light back into the
material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not name one. The rays of a telecentric image cross the axis at the concave
  mirror, surface 15.
- Aperture: the patent gives the numerical aperture at the image, 0.58. The one at the object is
  calculated with the magnification.
- Straight drawing: the patent folds the light with a beam splitter cube. The table is drawn
  straight, so its 45 degree face is a plane mirror row without the angle.
- The way through the cube to the 45 degree face and on to the mirror is printed as one length. It
  is divided in two equal halves here. That changes nothing.
- With NA 0.58 the path difference on the axis is 0.046 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
