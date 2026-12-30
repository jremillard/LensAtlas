# Lithography lens with a concave mirror, 193 nm, NA 0.6, embodiment 2

- lens: US5668672A/table-2-1
- source: US5668672A
- example: Table 2-1, in text.md
- type: lithography, mirrors and lenses
- elements: 23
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

- Object at a distance of 111.403 from surface 1.
- Stop: surface 21.
- Numerical aperture at the object 0.15.
- Field: image heights up to 15.3.
- Image: surface 46, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 5471.605 | 15 | 1.50138 |  |
| 2 | sphere | 272.29 | 2.678 | air |  |
| 3 | sphere | 277.567 | 31.75 | 1.56019 |  |
| 4 | sphere | -278.59 | 0.5 | air |  |
| 5 | sphere | 307.964 | 38.658 | 1.56019 |  |
| 6 | sphere | -321.548 | 0.5 | air |  |
| 7 | sphere | -307.926 | 28.172 | 1.50138 |  |
| 8 | sphere | 185.54 | 116.871 | air |  |
| 9 | sphere | -6054.19 | 45 | 1.56019 |  |
| 10 | sphere | -326.561 | 3.925 | air |  |
| 11 | sphere | -437.618 | 18.547 | 1.50138 |  |
| 12 | sphere | 429.454 | 3.774 | air |  |
| 13 | sphere | 791.303 | 28.999 | 1.50138 |  |
| 14 | sphere | 197.545 | 13.348 | air |  |
| 15 | sphere | infinity | 170 | 1.56019 |  |
| 16 | sphere | infinity | 10 | air |  |
| 17 | sphere | -600.094 | -10 | mirror | concave mirror |
| 18 | sphere | infinity | -85 | 1.56019 |  |
| 19 | sphere | infinity | 85 | mirror | 45 degree face |
| 20 | sphere | infinity | 5 | air |  |
| 21 | sphere | infinity | 18.267 | air | stop |
| 22 | sphere | -228.968 | 15 | 1.56019 |  |
| 23 | sphere | 602.629 | 1 | air |  |
| 24 | sphere | 596.556 | 39.12 | 1.50138 |  |
| 25 | sphere | -193.759 | 0.5 | air |  |
| 26 | sphere | -198.735 | 15.599 | 1.56019 |  |
| 27 | sphere | 414.383 | 1.371 | air |  |
| 28 | sphere | 466.129 | 43.827 | 1.50138 |  |
| 29 | sphere | -250.352 | 0.5 | air |  |
| 30 | sphere | 607.92 | 26.66 | 1.50138 |  |
| 31 | sphere | -570.532 | 0.5 | air |  |
| 32 | sphere | 319.703 | 24.752 | 1.50138 |  |
| 33 | sphere | 5248.17 | 0.5 | air |  |
| 34 | sphere | 150.926 | 44.958 | 1.50138 |  |
| 35 | sphere | -11154.64 | 0.5 | air |  |
| 36 | sphere | 6931.942 | 15 | 1.56019 |  |
| 37 | sphere | 324.944 | 0.5 | air |  |
| 38 | sphere | 123.172 | 38.693 | 1.50138 |  |
| 39 | sphere | 27743.95 | 0.506 | air |  |
| 40 | sphere | -22043.85 | 15 | 1.56019 |  |
| 41 | sphere | 73.84 | 8.552 | air |  |
| 42 | sphere | 103.2 | 33.698 | 1.50138 |  |
| 43 | sphere | 346.408 | 1.818 | air |  |
| 44 | sphere | 217.213 | 33.291 | 1.56019 |  |
| 45 | sphere | 1371.742 | 15 | air |  |
| 46 | sphere | infinity |  |  | image |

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
- With NA 0.6 the path difference on the axis is 0.085 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
