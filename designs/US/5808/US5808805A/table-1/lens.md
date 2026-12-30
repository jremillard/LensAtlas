# Lithography lens with a concave mirror, 193 nm, NA 0.4, embodiment 1

- lens: US5808805A/table-1
- source: US5808805A
- example: Table 1, in text.md
- type: lithography, mirrors and lenses
- elements: 23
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
- Stop: surface 30.
- Numerical aperture at the object 0.1.
- Field: object heights up to 30.
- Image: surface 47, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 45.87 | 15 | 1.56100 |  |
| 2 | sphere | 321.75 | 7.5 | air |  |
| 3 | sphere | 4161.48 | 6 | 1.56100 |  |
| 4 | sphere | 56.56 | 11.7 | air |  |
| 5 | sphere | 243.98 | 10 | 1.56100 |  |
| 6 | sphere | -89.98 | 7.3 | air |  |
| 7 | sphere | -50.58 | 6 | 1.56100 |  |
| 8 | sphere | 46.8 | 5 | air |  |
| 9 | sphere | infinity | 30 | 1.56100 |  |
| 10 | sphere | infinity | 52.6 | air |  |
| 11 | sphere | infinity | 27 | air |  |
| 12 | sphere | -76.04 | 6.9 | 1.56100 |  |
| 13 | sphere | -140.44 | 4.1 | air |  |
| 14 | sphere | -89.27 | -4.1 | mirror | concave mirror |
| 15 | sphere | -140.44 | -6.9 | 1.56100 |  |
| 16 | sphere | -76.04 | -79.6 | air |  |
| 17 | sphere | infinity | -30 | 1.56100 |  |
| 18 | sphere | infinity | -5 | air |  |
| 19 | sphere | 41.51 | -6 | 1.56100 |  |
| 20 | sphere | 39.05 | -1 | air |  |
| 21 | sphere | -244.39 | -10 | 1.56100 |  |
| 22 | sphere | 64.38 | -1 | air |  |
| 23 | sphere | 140.6 | -6 | 1.56100 |  |
| 24 | sphere | 82.2 | -1 | air |  |
| 25 | sphere | -146.49 | -9.4 | 1.56100 |  |
| 26 | sphere | 114.12 | -32.9 | air |  |
| 27 | sphere | -84.53 | -6 | 1.56100 |  |
| 28 | sphere | 182.36 | -1 | air |  |
| 29 | sphere | -48.17 | -6 | 1.56100 |  |
| 30 | sphere | -194.47 | -4 | air |  |
| 31 | sphere | 48.51 | -5.6 | 1.56100 |  |
| 32 | sphere | -58.04 | -4.3 | air |  |
| 33 | sphere | -207.4 | -8.2 | 1.56100 |  |
| 34 | sphere | 118.99 | -0.3 | air |  |
| 35 | sphere | -103.13 | -8.2 | 1.56100 |  |
| 36 | sphere | 61.92 | -3.7 | air |  |
| 37 | sphere | 38.44 | -6.7 | 1.56100 |  |
| 38 | sphere | 42.44 | -1 | air |  |
| 39 | sphere | -308.23 | -8 | 1.56100 |  |
| 40 | sphere | 71.28 | -1 | air |  |
| 41 | sphere | -19.58 | -5.7 | 1.56100 |  |
| 42 | sphere | -16.97 | -2.5 | air |  |
| 43 | sphere | -19.43 | -8 | 1.56100 |  |
| 44 | sphere | -51.61 | -0.5 | air |  |
| 45 | sphere | -108.17 | -3.7 | 1.56100 |  |
| 46 | sphere | -39.1 | -7.200953 | air |  |
| 47 | sphere | infinity |  |  | image |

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
  lenses L36 and L37. That is the space behind surface 30.
- Aperture: the patent gives the numerical aperture at the image, 0.4. The one at the object is
  calculated with the magnification.
- Field: the object height is printed.
- Straight drawing: the patent folds the light with a small plane mirror near the picture in
  between. The table is drawn straight.
- Last thickness: the patent prints 7. The paraxial image of the table lies at 7.201, and the last
  thickness is that.
- With NA 0.4 the path difference on the axis is 0.74 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
