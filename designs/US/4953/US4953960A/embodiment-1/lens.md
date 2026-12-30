# Lithography lens with mirrors, 248 nm, NA 0.45

- lens: US4953960A/embodiment-1
- source: US4953960A
- example: Table I, in text.md
- type: lithography, mirrors and lenses
- elements: 16
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.45
- wavelength_um: 0.248
- reading: AI

## Description

A reduction system for wafer steppers with ultraviolet light of 248 nm, by Williamson, from the
patent "Optical reduction system". Lens groups and a concave mirror form the image.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 248 nm, the wavelength of the lens.

## System

- Object at a distance of 17.9079 from surface 1.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- Numerical aperture at the object 0.1125.
- Field: image heights up to 15.
- Image: surface 31, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 154.729 | 17.442 | 1.50839 |  |
| 2 | sphere | 147.836 | 17.86 | air |  |
| 3 | sphere | 642.694 | 17.442 | 1.50839 |  |
| 4 | sphere | -939.006 | 240.837 | air |  |
| 5 | sphere | -236.132 | 20.93 | 1.50839 |  |
| 6 | sphere | -343.127 | 85.549 | air |  |
| 7 | sphere | 694.2 | 25.116 | 1.50839 |  |
| 8 | sphere | -370.976 | 175.727 | air |  |
| 9 | sphere | infinity | 120.558 | 1.50839 |  |
| 10 | sphere | infinity | 2.016 | air |  |
| 11 | sphere | 540.41 | 13.953 | 1.50839 |  |
| 12 | sphere | -299.296 | 4.842 | air |  |
| 13 | sphere | -184.842 | 7.757 | 1.50839 |  |
| 14 | sphere | 2217.512 | 8.155 | air |  |
| 15 | sphere | -305.041 | -8.155 | mirror | mirror |
| 16 | sphere | 2217.512 | -7.757 | 1.50839 |  |
| 17 | sphere | -184.842 | -4.842 | air |  |
| 18 | sphere | -299.296 | -13.953 | 1.50839 |  |
| 19 | sphere | 540.41 | -2.016 | air |  |
| 20 | sphere | infinity | -55.814 | 1.50839 |  |
| 21 | sphere | infinity | 61.395 | mirror | plane mirror |
| 22 | sphere | infinity | 1.101 | air |  |
| 23 | sphere | 90.557 | 11.163 | 1.50839 |  |
| 24 | sphere | 184.45 | 2.016 | air |  |
| 25 | sphere | 75.556 | 11.163 | 1.50839 |  |
| 26 | sphere | 64.512 | 5.262 | air |  |
| 27 | sphere | 113.909 | 32.289 | 1.50839 |  |
| 28 | sphere | 813.059 | 1.116 | air |  |
| 29 | sphere | 211.059 | 6.455 | 1.50839 |  |
| 30 | sphere | infinity | 5.581 | air |  |
| 31 | sphere | infinity |  |  | image |

The number in the material column is the index at 248 nm. A mirror sends the light back into the
material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that the image side is telecentric. With the stop
  at surface 14 the middle rays reach the image nearly straight, so that is the best guess.
- Aperture: the patent gives the numerical aperture at the image, 0.45. The one at the object is
  calculated with the magnification.
- Field: the image field has a diameter of 30 mm.
- Object distance: not printed. It is calculated from the printed image distance 5.581, and the
  magnification follows from it.
- Straight drawing: the patent folds the light with a beam splitter cube. The table is drawn
  straight, so its 45 degree face is a plane mirror row without the angle.
- With NA 0.45 the path difference on the axis is 0.46 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
