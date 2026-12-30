# Lithography lens with a concave mirror, 193 nm, NA 0.6, embodiment 1

- lens: US5668672A/table-1-1
- source: US5668672A
- example: Table 1-1, in text.md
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

- Object at a distance of 94.539 from surface 1.
- Stop: surface 23.
- Numerical aperture at the object 0.15.
- Field: image heights up to 15.3.
- Image: surface 48, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 5313.04 | 42.33 | 1.56019 |  |
| 2 | sphere | -329.118 | 23.191 | air |  |
| 3 | sphere | -454.958 | 18.864 | 1.50138 |  |
| 4 | sphere | 272.492 | 31.123 | air |  |
| 5 | sphere | 338.834 | 31.042 | 1.56019 |  |
| 6 | sphere | -344.186 | 0.5 | air |  |
| 7 | sphere | 229.022 | 45 | 1.56019 |  |
| 8 | sphere | 184.586 | 2.298 | air |  |
| 9 | sphere | 208.542 | 45 | 1.56019 |  |
| 10 | sphere | 173.2582 | 56.174 | air |  |
| 11 | sphere | -4435.97 | 42.86 | 1.56019 |  |
| 12 | sphere | -244.757 | 0.5 | air |  |
| 13 | sphere | -288.84 | 45 | 1.50138 |  |
| 14 | sphere | 233.444 | 5.342 | air |  |
| 15 | sphere | 433 | 29.121 | 1.56019 |  |
| 16 | sphere | 268.594 | 10.042 | air |  |
| 17 | sphere | infinity | 170 | 1.56019 |  |
| 18 | sphere | infinity | 10 | air |  |
| 19 | sphere | -623.184 | -10 | mirror | concave mirror |
| 20 | sphere | infinity | -85 | 1.56019 |  |
| 21 | sphere | infinity | 85 | mirror | 45 degree face |
| 22 | sphere | infinity | 20 | air |  |
| 23 | sphere | infinity | 22.917 | air | stop |
| 24 | sphere | -246.212 | 19.407 | 1.56019 |  |
| 25 | sphere | 1018.29 | 0.657 | air |  |
| 26 | sphere | 1228.97 | 32.523 | 1.50138 |  |
| 27 | sphere | -190.064 | 0.5 | air |  |
| 28 | sphere | -191.929 | 15 | 1.56019 |  |
| 29 | sphere | 424.92 | 1.933 | air |  |
| 30 | sphere | 503.632 | 37.933 | 1.50138 |  |
| 31 | sphere | -260.38 | 0.5 | air |  |
| 32 | sphere | 441.375 | 32.753 | 1.50138 |  |
| 33 | sphere | -563.177 | 0.5 | air |  |
| 34 | sphere | 378.243 | 23.321 | 1.50138 |  |
| 35 | sphere | -13558.17 | 0.5 | air |  |
| 36 | sphere | 152.386 | 44.866 | 1.50138 |  |
| 37 | sphere | 3098 | 0.5 | air |  |
| 38 | sphere | 2231.92 | 15.006 | 1.56019 |  |
| 39 | sphere | 296.582 | 0.533 | air |  |
| 40 | sphere | 123.151 | 38.469 | 1.50138 |  |
| 41 | sphere | 7856.19 | 0.815 | air |  |
| 42 | sphere | 7240.66 | 15 | 1.56019 |  |
| 43 | sphere | 74.423 | 7.394 | air |  |
| 44 | sphere | 103.429 | 35.012 | 1.50138 |  |
| 45 | sphere | 292.945 | 1.711 | air |  |
| 46 | sphere | 192.719 | 34.643 | 1.56019 |  |
| 47 | sphere | 1452.82 | 15 | air |  |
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
- Misprints: the patent prints the radius of surface 1 as -5313.04 and of surface 10 as 1732.58. The
  text calls the first lens double convex and the lens with surface 10 a negative meniscus. 5313.04
  and 173.258 are used.
- Straight drawing: the patent folds the light with a beam splitter cube. The table is drawn
  straight, so its 45 degree face is a plane mirror row without the angle.
- Field: 15.3 mm is printed for embodiments 2 and 3, which cover the same slit.
- With this correction the path difference on the axis at NA 0.6 is 0.28 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
