# Lithography lens with a concave mirror, 193 nm, NA 0.5, embodiment 2

- lens: US5808805A/table-2
- source: US5808805A
- example: Table 2, in text.md
- type: lithography, mirrors and lenses
- elements: 23
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.5
- wavelength_um: 0.193
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 193 nm, by Nikon, from the patent
"Exposure apparatus having catadioptric projection optical system". The light passes a group of
lenses, a concave mirror and the same lenses again, makes a picture in between, is folded by a plane
mirror and goes through the last groups. Lenses of quartz.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 193 nm, the wavelength of the lens.

## System

- Object at a distance of 2.2 from surface 1.
- Stop: not given in the text. Use surface 29. No expected value depends on it.
- Numerical aperture at the object 0.125.
- Field: object heights up to 22.
- Image: surface 46, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 45.63 | 10 | 1.56100 |  |
| 2 | sphere | -183.72 | 12 | air |  |
| 3 | sphere | -91.37 | 6 | 1.56100 |  |
| 4 | sphere | 47.38 | 11.7 | air |  |
| 5 | sphere | -221.1 | 10 | 1.56100 |  |
| 6 | sphere | -98.95 | 7.3 | air |  |
| 7 | sphere | -110.83 | 6 | 1.56100 |  |
| 8 | sphere | 66.11 | 3 | air |  |
| 9 | sphere | infinity | 40 | 1.56100 |  |
| 10 | sphere | infinity | 77.7 | air |  |
| 11 | sphere | -78.96 | 7.2 | 1.56100 |  |
| 12 | sphere | -145.84 | 4.3 | air |  |
| 13 | sphere | -92.7 | -4.3 | mirror | concave mirror |
| 14 | sphere | -145.84 | -7.2 | 1.56100 |  |
| 15 | sphere | -78.96 | -77.7 | air |  |
| 16 | sphere | infinity | -40 | 1.56100 |  |
| 17 | sphere | infinity | -4 | air |  |
| 18 | sphere | 40.58 | -6 | 1.56100 |  |
| 19 | sphere | 36.69 | -1 | air |  |
| 20 | sphere | -212.61 | -10 | 1.56100 |  |
| 21 | sphere | 65.47 | -1 | air |  |
| 22 | sphere | 134.41 | -6 | 1.56100 |  |
| 23 | sphere | 75.11 | -1 | air |  |
| 24 | sphere | -319.62 | -9.4 | 1.56100 |  |
| 25 | sphere | 119.09 | -32.9 | air |  |
| 26 | sphere | -56.25 | -6 | 1.56100 |  |
| 27 | sphere | 120.67 | -1 | air |  |
| 28 | sphere | -49.04 | -6 | 1.56100 |  |
| 29 | sphere | -99.71 | -4 | air |  |
| 30 | sphere | 48.5 | -5.6 | 1.56100 |  |
| 31 | sphere | -54.15 | -4.3 | air |  |
| 32 | sphere | 361.48 | -8.2 | 1.56100 |  |
| 33 | sphere | 76.92 | -0.3 | air |  |
| 34 | sphere | -145.52 | -8.2 | 1.56100 |  |
| 35 | sphere | 71.54 | -3.7 | air |  |
| 36 | sphere | 37.19 | -6.7 | 1.56100 |  |
| 37 | sphere | 41.33 | -1 | air |  |
| 38 | sphere | -194.05 | -8 | 1.56100 |  |
| 39 | sphere | 62.51 | -1 | air |  |
| 40 | sphere | -17.77 | -5.7 | 1.56100 |  |
| 41 | sphere | -13.88 | -2.5 | air |  |
| 42 | sphere | -17.52 | -8 | 1.56100 |  |
| 43 | sphere | -93.95 | -0.5 | air |  |
| 44 | sphere | -98.19 | -3.7 | 1.56100 |  |
| 45 | sphere | -31.3 | -7.139444 | air |  |
| 46 | sphere | infinity |  |  | image |

The number in the material column is the index at 193 nm. A mirror sends the light back into the
material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is in this embodiment. In the first one, which has the same
  lenses there, it lies behind the lens L36. That is surface 29 here.
- Aperture: the patent gives the numerical aperture at the image, 0.5. The one at the object is
  calculated with the magnification.
- Field: the object height is printed.
- Straight drawing: the patent folds the light with a small plane mirror near the picture in
  between. The table is drawn straight.
- Last thickness: the patent prints 7. The paraxial image of the table lies at 7.1394, and the last
  thickness is that.
- With NA 0.5 the path difference on the axis is 1.1 wavelengths. The table has only two decimals.
- The light passes surface 12 twice, the second time as surface 14. The patent prints 145.84 first
  and 145.54 later. US5999333A prints the same table with 145.84 both times, and this is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
