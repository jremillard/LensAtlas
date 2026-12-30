# Lithography lens with a concave mirror, 248 nm, NA 0.52, table 1

- lens: US5402267A/table-1
- source: US5402267A
- example: Table 1, in text.md
- type: lithography, mirrors and lenses
- elements: 14
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.52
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

- Object at a distance of 77.232 from surface 1.
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- Numerical aperture at the object 0.13.
- Field: image heights up to 15.
- Image: surface 27, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 575.01 | 25 | 1.50855 |  |
| 2 | sphere | -493.082 | 212.823 | air |  |
| 3 | sphere | 171.143 | 46 | 1.50855 |  |
| 4 | sphere | -386.583 | 2.289 | air |  |
| 5 | sphere | -961.355 | 16 | 1.50855 |  |
| 6 | sphere | 154.896 | 59.176 | air |  |
| 7 | sphere | -124.348 | 14.5 | 1.50855 |  |
| 8 | sphere | -319.079 | 72.017 | air |  |
| 9 | sphere | 743.787 | 43 | 1.50855 |  |
| 10 | sphere | -191.051 | 22.341 | air |  |
| 11 | sphere | -155.712 | 16 | 1.50855 |  |
| 12 | sphere | -238.213 | 2 | air |  |
| 13 | sphere | infinity | 154 | 1.50855 |  |
| 14 | sphere | infinity | 12 | air |  |
| 15 | sphere | -315.267 | -12 | mirror |  |
| 16 | sphere | infinity | -77 | 1.50855 |  |
| 17 | sphere | infinity | 77 | mirror |  |
| 18 | sphere | infinity | 7.527 | air |  |
| 19 | sphere | -213.024 | 7.8 | 1.50855 |  |
| 20 | sphere | -293.203 | 0.5 | air |  |
| 21 | sphere | 117.503 | 11.1 | 1.50855 |  |
| 22 | sphere | 1129.495 | 0.848 | air |  |
| 23 | sphere | 76.71 | 23.272 | 1.50855 |  |
| 24 | sphere | 56.455 | 3.958 | air |  |
| 25 | sphere | 79.103 | 9.745 | 1.50855 |  |
| 26 | sphere | -3233.755 | 5 | air |  |
| 27 | sphere | infinity |  |  | image |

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
- Aperture: the patent gives the numerical aperture at the image, 0.52. The one at the object is
  calculated with the magnification.
- Misprint: the patent prints the radius of surface 3 as -171.143. Only with the other sign the
  printed magnification and image distance follow. 171.143 is used.
- Straight drawing: the patent folds the light with a beam splitter cube. The table is drawn
  straight, so its 45 degree face is a plane mirror row without the angle.
- The way through the cube to the 45 degree face and on to the mirror is printed as one length. It
  is divided in two equal halves here. That changes nothing.
- With this correction the path difference on the axis at NA 0.52 is 0.019 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
