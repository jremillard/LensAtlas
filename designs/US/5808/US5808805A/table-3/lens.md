# Lithography lens with a concave mirror, 193 nm, NA 0.4, embodiment 3

- lens: US5808805A/table-3
- source: US5808805A
- example: Table 3, in text.md
- type: lithography, mirrors and lenses
- elements: 21
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.4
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
- Stop: surface 25.
- Numerical aperture at the object 0.1.
- Field: object heights up to 26.
- Image: surface 45, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 38.17 | 10 | 1.56100 |  |
| 2 | sphere | 76.72 | 12 | air |  |
| 3 | sphere | 142.94 | 6 | 1.56100 |  |
| 4 | sphere | 32.99 | 11.7 | air |  |
| 5 | sphere | 36.73 | 10 | 1.56100 |  |
| 6 | sphere | -337.52 | 6.5 | air |  |
| 7 | sphere | -51.05 | 6 | 1.56100 |  |
| 8 | sphere | 46.99 | 34.6 | air |  |
| 9 | sphere | infinity | 30.3 | air |  |
| 10 | sphere | infinity | 69.6 | air |  |
| 11 | sphere | -87.27 | 8 | 1.56100 |  |
| 12 | sphere | -177.44 | 4.8 | air |  |
| 13 | sphere | -101.17 | -4.8 | mirror | concave mirror |
| 14 | sphere | -177.44 | -8 | 1.56100 |  |
| 15 | sphere | -87.27 | -100 | air |  |
| 16 | sphere | infinity | -14.6 | air |  |
| 17 | sphere | 36.36 | -8 | 1.56100 |  |
| 18 | sphere | 40.19 | -1 | air |  |
| 19 | sphere | 579.38 | -6 | 1.56100 |  |
| 20 | sphere | 39.93 | -1 | air |  |
| 21 | sphere | 280.59 | -8 | 1.56100 |  |
| 22 | sphere | 108.42 | -1 | air |  |
| 23 | sphere | -140.91 | -9.4 | 1.56100 |  |
| 24 | sphere | 191.84 | -32.9 | air |  |
| 25 | sphere | -92.51 | -8 | 1.56100 |  |
| 26 | sphere | 164.05 | -1 | air |  |
| 27 | sphere | -58.31 | -7 | 1.56100 |  |
| 28 | sphere | -427.83 | -4 | air |  |
| 29 | sphere | 43.79 | -4 | 1.56100 |  |
| 30 | sphere | -1615.36 | -3 | air |  |
| 31 | sphere | 48.72 | -8.2 | 1.56100 |  |
| 32 | sphere | 43.49 | -0.3 | air |  |
| 33 | sphere | -165.95 | -8.2 | 1.56100 |  |
| 34 | sphere | 82.87 | -3.7 | air |  |
| 35 | sphere | 43.1 | -6.7 | 1.56100 |  |
| 36 | sphere | 50.06 | -1 | air |  |
| 37 | sphere | -75.16 | -7 | 1.56100 |  |
| 38 | sphere | 168.78 | -1 | air |  |
| 39 | sphere | -21.81 | -7 | 1.56100 |  |
| 40 | sphere | -17.17 | -3 | air |  |
| 41 | sphere | -21.02 | -8 | 1.56100 |  |
| 42 | sphere | -97.85 | -1 | air |  |
| 43 | sphere | -17.8 | -3.7 | 1.56100 |  |
| 44 | sphere | -13.1 | -7.088241 | air |  |
| 45 | sphere | infinity |  |  | image |

The number in the material column is the index at 193 nm. A mirror sends the light back into the
material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts the aperture stop at the Fourier plane inside the third group, between the
  lenses L34 and L35. The rays of a telecentric image cross the axis just behind that space, so its
  end, surface 25, is taken.
- Aperture: the patent gives the numerical aperture at the image, 0.4. The one at the object is
  calculated with the magnification.
- Field: the object height is printed.
- Straight drawing: the patent folds the light with a small plane mirror near the picture in
  between. The table is drawn straight.
- Last thickness: the patent prints 6.9. The paraxial image of the table lies at 7.0882, and the
  last thickness is that.
- With NA 0.4 the path difference on the axis is 0.044 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
