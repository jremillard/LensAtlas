# Lithography lens with a concave mirror, 193 nm, NA 0.6, embodiment 3

- lens: US5668672A/table-3-1
- source: US5668672A
- example: Table 3-1, in text.md
- type: lithography, mirrors and lenses
- elements: 24
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- wavelength_um: 0.1934
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 193 nm, by Nikon, from the patent
"Catadioptric system and exposure apparatus having the same". A beam splitter cube sends the light
to a concave mirror and lets it through on the way back. Lenses of quartz and calcium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 193.4 nm, the wavelength of the lens.

## System

- Object at a distance of 96.384 from surface 1.
- Stop: surface 23.
- Numerical aperture at the object 0.15.
- Field: image heights up to 15.3.
- Image: surface 48, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 1566.352 | 33.601 | 1.56019 |  |
| 2 | sphere | -258.445 | 42.686 | air |  |
| 3 | sphere | -303.358 | 35 | 1.50138 |  |
| 4 | sphere | 254.513 | 39.688 | air |  |
| 5 | sphere | 408.129 | 35 | 1.56019 |  |
| 6 | sphere | -292.562 | 0.5 | air |  |
| 7 | sphere | 238.98 | 28.106 | 1.56019 |  |
| 8 | sphere | 177.718 | 35.52 | air |  |
| 9 | sphere | 236.585 | 35 | 1.56019 |  |
| 10 | sphere | 258.786 | 35.249 | air |  |
| 11 | sphere | -1574.83 | 35 | 1.56019 |  |
| 12 | sphere | -195.65 | 0.5 | air |  |
| 13 | sphere | -220.429 | 25 | 1.50138 |  |
| 14 | sphere | 228.713 | 7.071 | air |  |
| 15 | sphere | 380.419 | 35 | 1.56019 |  |
| 16 | sphere | 274.848 | 10.847 | air |  |
| 17 | sphere | infinity | 170 | 1.56019 |  |
| 18 | sphere | infinity | 10 | air |  |
| 19 | sphere | -644.053 | -10 | mirror | concave mirror |
| 20 | sphere | infinity | -85 | 1.56019 |  |
| 21 | sphere | infinity | 85 | mirror | 45 degree face |
| 22 | sphere | infinity | 10 | air |  |
| 23 | sphere | infinity | 16.475 | air | stop |
| 24 | sphere | -240.493 | 27.541 | 1.56019 |  |
| 25 | sphere | 609.289 | 0.5 | air |  |
| 26 | sphere | 648.361 | 39.879 | 1.50138 |  |
| 27 | sphere | -161.54 | 0.5 | air |  |
| 28 | sphere | -161.204 | 15 | 1.56019 |  |
| 29 | sphere | 432.174 | 2.34 | air |  |
| 30 | sphere | 513.767 | 39.791 | 1.50138 |  |
| 31 | sphere | -245.896 | 0.5 | air |  |
| 32 | sphere | 397.672 | 35 | 1.50138 |  |
| 33 | sphere | -1373.4 | 0.5 | air |  |
| 34 | sphere | 350.822 | 28.205 | 1.50138 |  |
| 35 | sphere | -1504.43 | 0.5 | air |  |
| 36 | sphere | 152.096 | 44.808 | 1.50138 |  |
| 37 | sphere | -3015.12 | 0.546 | air |  |
| 38 | sphere | -3831.93 | 15.302 | 1.56019 |  |
| 39 | sphere | 292.927 | 0.657 | air |  |
| 40 | sphere | 122.588 | 34.934 | 1.50138 |  |
| 41 | sphere | 1224.997 | 0.539 | air |  |
| 42 | sphere | 1218.161 | 15.188 | 1.56019 |  |
| 43 | sphere | 74.562 | 8.605 | air |  |
| 44 | sphere | 108.074 | 35 | 1.56019 |  |
| 45 | sphere | 377.013 | 1.406 | air |  |
| 46 | sphere | 259.877 | 35 | 1.56019 |  |
| 47 | sphere | 767.722 | 15 | air |  |
| 48 | sphere | infinity |  |  | image |

The number in the material column is the index at 193.4 nm. A mirror sends the light back into the
material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.6. The one at the object is
  calculated with the magnification.
- Straight drawing: the patent folds the light with a beam splitter cube. The table is drawn
  straight, so its 45 degree face is a plane mirror row without the angle.
- Field: the slit on the wafer is 30 mm x 6 mm, inside image heights of 15.3 mm.
- With NA 0.6 the path difference on the axis is 0.074 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
