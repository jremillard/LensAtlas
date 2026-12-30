# Lithography lens with a concave mirror, 193 nm, NA 0.6, embodiment 4

- lens: US5808805A/table-4
- source: US5808805A
- example: Table 4, in text.md
- type: lithography, mirrors and lenses
- elements: 23
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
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
- Stop: surface 33.
- Numerical aperture at the object 0.15.
- Field: object heights up to 20.
- Image: surface 46, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 43.62 | 8 | 1.56100 |  |
| 2 | sphere | 319.17 | 12.6 | air |  |
| 3 | sphere | -250.41 | 6 | 1.56100 |  |
| 4 | sphere | 42.75 | 11.7 | air |  |
| 5 | sphere | 1371.37 | 10 | 1.56100 |  |
| 6 | sphere | -83 | 7.3 | air |  |
| 7 | sphere | -46.47 | 6 | 1.56100 |  |
| 8 | sphere | 73.09 | 5 | air |  |
| 9 | sphere | infinity | 40 | 1.56100 |  |
| 10 | sphere | infinity | 60.7 | air |  |
| 11 | sphere | -78.96 | 7.2 | 1.56100 |  |
| 12 | sphere | -145.84 | 4.3 | air |  |
| 13 | sphere | -92.7 | -4.3 | mirror | concave mirror |
| 14 | sphere | -145.84 | -7.2 | 1.56100 |  |
| 15 | sphere | -78.96 | -60.7 | air |  |
| 16 | sphere | infinity | -40 | 1.56100 |  |
| 17 | sphere | infinity | -40 | air |  |
| 18 | sphere | 48.19 | -6 | 1.56100 |  |
| 19 | sphere | 39.43 | -1 | air |  |
| 20 | sphere | -99.65 | -10 | 1.56100 |  |
| 21 | sphere | 69.37 | -1 | air |  |
| 22 | sphere | 82.13 | -6 | 1.56100 |  |
| 23 | sphere | 95.92 | -1 | air |  |
| 24 | sphere | -426.51 | -8.4 | 1.56100 |  |
| 25 | sphere | 155.92 | -32.9 | air |  |
| 26 | sphere | -65.87 | -7 | 1.56100 |  |
| 27 | sphere | 861 | -1 | air |  |
| 28 | sphere | -45.43 | -6 | 1.56100 |  |
| 29 | sphere | -144.51 | -6 | air |  |
| 30 | sphere | 47.72 | -3.6 | 1.56100 |  |
| 31 | sphere | -69.88 | -4.3 | air |  |
| 32 | sphere | 139.82 | -6.2 | 1.56100 |  |
| 33 | sphere | 63.75 | -3.3 | air |  |
| 34 | sphere | -164.2 | -7.2 | 1.56100 |  |
| 35 | sphere | 61.66 | -3.7 | air |  |
| 36 | sphere | 35.4 | -6.7 | 1.56100 |  |
| 37 | sphere | 42.77 | -1 | air |  |
| 38 | sphere | -194.25 | -8 | 1.56100 |  |
| 39 | sphere | 64 | -1 | air |  |
| 40 | sphere | -21.24 | -5.7 | 1.56100 |  |
| 41 | sphere | -16.45 | -1.5 | air |  |
| 42 | sphere | -17.66 | -9 | 1.56100 |  |
| 43 | sphere | -103.14 | -0.5 | air |  |
| 44 | sphere | -60.8 | -3.7 | 1.56100 |  |
| 45 | sphere | -40.36 | -7.121298 | air |  |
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

- Stop: the text puts the aperture stop at the Fourier plane inside the third group, between the
  lenses L38 and L39. That is the space behind surface 33.
- Aperture: the patent gives the numerical aperture at the image, 0.6. The one at the object is
  calculated with the magnification.
- Field: the object height is printed.
- Straight drawing: the patent folds the light with a small plane mirror near the picture in
  between. The table is drawn straight.
- Last thickness: not printed. It is the paraxial image distance of the table.
- With NA 0.6 the path difference on the axis is 2.2 wavelengths. The table has only two decimals.
- The table was read by an AI from the text of the patent and traced before it was taken.
