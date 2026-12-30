# Lithography lens with a mirror, 193 nm, NA 0.7, table 3

- lens: US6496306B1/table-3
- source: US6496306B1
- example: Table 3, in text.md
- type: lithography, mirrors and lenses
- elements: 33
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.7
- wavelength_um: 0.1933
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 193 nm, by Zeiss, from the patent
"Catadioptric optical system and exposure apparatus having the same". A group of lenses with a
concave mirror corrects the color.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 193.3 nm, the wavelength of the lens.

## System

- Object at a distance of 40 from surface 1.
- Stop: surface 50.
- Numerical aperture at the object 0.175.
- Field: image heights up to 13.8.
- Image: surface 65, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 441.354 | 20 | 1.560289 |  |
| 2 | sphere | -3082.575 | 486.58 | air |  |
| 3 | sphere | 379.755 | 40 | 1.501455 |  |
| 4 | sphere | -503.571 | 10.819 | air |  |
| 5 | sphere | -538.291 | 15 | 1.560289 |  |
| 6 | sphere | -11216 | 23 | air |  |
| 7 | sphere | -289.982 | 15 | 1.560289 |  |
| 8 | sphere | 1481.373 | 35.434 | air |  |
| 9 | sphere | -212.61 | 15 | 1.560289 |  |
| 10 | sphere | -422.622 | 10.747 | air |  |
| 11 | sphere | -281.484 | -10.747 | mirror | mirror |
| 12 | sphere | -422.622 | -15 | 1.560289 |  |
| 13 | sphere | -212.61 | -35.434 | air |  |
| 14 | sphere | 1481.373 | -15 | 1.560289 |  |
| 15 | sphere | -289.982 | -23 | air |  |
| 16 | sphere | -11216 | -15 | 1.560289 |  |
| 17 | sphere | -538.291 | -10.819 | air |  |
| 18 | sphere | -503.571 | -40 | 1.501455 |  |
| 19 | sphere | 379.755 | -391.58 | air |  |
| 20 | sphere | infinity | 95 | mirror | plane mirror |
| 21 | sphere | 304.777 | 35 | 1.560289 |  |
| 22 | sphere | -414.139 | 36.096 | air |  |
| 23 | sphere | -217.633 | 15 | 1.560289 |  |
| 24 | sphere | 291.419 | 15.871 | air |  |
| 25 | sphere | 372.431 | 48 | 1.560289 |  |
| 26 | sphere | -351.209 | 1 | air |  |
| 27 | sphere | 478.05 | 34 | 1.560289 |  |
| 28 | sphere | -840.313 | 52.353 | air |  |
| 29 | sphere | 336.231 | 20 | 1.560289 |  |
| 30 | sphere | 175.364 | 55.562 | air |  |
| 31 | sphere | -230.487 | 17 | 1.560289 |  |
| 32 | sphere | -430.797 | 1 | air |  |
| 33 | sphere | 648.294 | 40 | 1.560289 |  |
| 34 | sphere | -404.757 | 99.81 | air |  |
| 35 | sphere | 527.066 | 30 | 1.560289 |  |
| 36 | sphere | -13296 | 1 | air |  |
| 37 | sphere | 288.592 | 22 | 1.560289 |  |
| 38 | sphere | 167.355 | 54.577 | air |  |
| 39 | sphere | -201.179 | 20 | 1.560289 |  |
| 40 | sphere | -801.011 | 103.872 | air |  |
| 41 | sphere | -585.801 | 36 | 1.560289 |  |
| 42 | sphere | -252.132 | 1 | air |  |
| 43 | sphere | 457.102 | 17 | 1.560289 |  |
| 44 | sphere | 260.61 | 9.58 | air |  |
| 45 | sphere | 343.579 | 43 | 1.560289 |  |
| 46 | sphere | -739.447 | 1 | air |  |
| 47 | sphere | 226.319 | 18.5 | 1.560289 |  |
| 48 | sphere | 173.228 | 16.103 | air |  |
| 49 | sphere | 272.22 | 34 | 1.560289 |  |
| 50 | sphere | -7972.902 | 1 | air | stop |
| 51 | sphere | 165.067 | 34 | 1.560289 |  |
| 52 | sphere | 374.04 | 12.889 | air |  |
| 53 | sphere | 2219.918 | 22 | 1.501455 |  |
| 54 | sphere | -490.695 | 0.1 | air |  |
| 55 | sphere | -715.705 | 12 | 1.560289 |  |
| 56 | sphere | 134.285 | 0.1 | air |  |
| 57 | sphere | 123.907 | 36.879 | 1.560289 |  |
| 58 | sphere | 111.965 | 9.498 | air |  |
| 59 | sphere | 147.332 | 35 | 1.501455 |  |
| 60 | sphere | -967.651 | 0.1 | air |  |
| 61 | sphere | 115.241 | 69.555 | 1.560289 |  |
| 62 | sphere | 921.256 | 0.1 | air |  |
| 63 | sphere | 294.383 | 28.447 | 1.560289 |  |
| 64 | sphere | -500 | 15 | air |  |
| 65 | sphere | infinity |  |  | image |

The number in the material column is the index at 193.3 nm. A mirror sends the light back into the
material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.7. The one at the object is
  calculated with the magnification.
- Index: not printed. 1.560289 for quartz glass and 1.501455 for calcium fluoride at 193.3 nm are
  used.
- Field: a slit of 26 x 9 mm at the image.
- Straight drawing: the patent folds the light with a flat mirror. The table is drawn straight, and
  lenses before the concave mirror are listed twice because the light passes them twice.
- With NA 0.7 the path difference on the axis is 0.083 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
