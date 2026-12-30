# Lithography lens with a mirror, 193 nm, NA 0.7, table 7

- lens: US6496306B1/table-7
- source: US6496306B1
- example: Table 7, in text.md
- type: lithography, mirrors and lenses
- elements: 32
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

- Object at a distance of 35 from surface 1.
- Stop: surface 53.
- Numerical aperture at the object 0.175.
- Field: image heights up to 13.8.
- Image: surface 64, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 355.625 | 15 | 1.560289 |  |
| 2 | sphere | infinity | 477.919 | air |  |
| 3 | sphere | 621.321 | 30 | 1.560289 |  |
| 4 | sphere | 17349 | 15.577 | air |  |
| 5 | sphere | -522.771 | 15 | 1.560289 |  |
| 6 | sphere | 7450.061 | 28.795 | air |  |
| 7 | sphere | -279.969 | 15 | 1.560289 |  |
| 8 | sphere | -692.552 | 26.633 | air |  |
| 9 | sphere | -231.205 | 15 | 1.560289 |  |
| 10 | sphere | -419.76 | 13.994 | air |  |
| 11 | sphere | -283.256 | -13.994 | mirror | mirror |
| 12 | sphere | -419.76 | -15 | 1.560289 |  |
| 13 | sphere | -231.205 | -26.633 | air |  |
| 14 | sphere | -692.552 | -15 | 1.560289 |  |
| 15 | sphere | -279.969 | -28.795 | air |  |
| 16 | sphere | 7450.061 | -15 | 1.560289 |  |
| 17 | sphere | -522.771 | -15.577 | air |  |
| 18 | sphere | 17349 | -30 | 1.560289 |  |
| 19 | sphere | 621.321 | -384.919 | air |  |
| 20 | sphere | infinity | 103.131 | mirror | plane mirror |
| 21 | sphere | 363.52 | 35 | 1.560289 |  |
| 22 | sphere | -312.546 | 19.745 | air |  |
| 23 | sphere | -203.46 | 15 | 1.560289 |  |
| 24 | sphere | 417.901 | 4.913 | air |  |
| 25 | sphere | 637.371 | 44.999 | 1.560289 |  |
| 26 | sphere | -299.66 | 1 | air |  |
| 27 | sphere | 670.513 | 36 | 1.560289 |  |
| 28 | sphere | -607.949 | 99.443 | air |  |
| 29 | sphere | 409.543 | 20 | 1.560289 |  |
| 30 | sphere | 184.175 | 56.726 | air |  |
| 31 | sphere | -190.739 | 18 | 1.560289 |  |
| 32 | sphere | -300.666 | 1 | air |  |
| 33 | sphere | 2541.548 | 35 | 1.560289 |  |
| 34 | sphere | -423.211 | 82.343 | air |  |
| 35 | sphere | 529.976 | 40 | 1.560289 |  |
| 36 | sphere | -575.433 | 1 | air |  |
| 37 | sphere | 338.904 | 22 | 1.560289 |  |
| 38 | sphere | 161.992 | 77.036 | air |  |
| 39 | sphere | -180.232 | 20 | 1.560289 |  |
| 40 | sphere | -286.886 | 60.23 | air |  |
| 41 | sphere | 1358.39 | 50 | 1.560289 |  |
| 42 | sphere | -310.335 | 1 | air |  |
| 43 | sphere | 299.546 | 17 | 1.560289 |  |
| 44 | sphere | 185.33 | 22.475 | air |  |
| 45 | sphere | 318.393 | 15 | 1.560289 |  |
| 46 | sphere | 240.343 | 11.47 | air |  |
| 47 | sphere | 351.936 | 35 | 1.560289 |  |
| 48 | sphere | -1892.972 | 1 | air |  |
| 49 | sphere | 241.744 | 18.5 | 1.560289 |  |
| 50 | sphere | 201.167 | 6.992 | air |  |
| 51 | sphere | 233.761 | 35 | 1.560289 |  |
| 52 | sphere | 1187.547 | 0 | air |  |
| 53 | sphere | infinity | 6.993 | air | stop |
| 54 | sphere | 173.633 | 65 | 1.501436 |  |
| 55 | sphere | -647.63 | 0.1 | air |  |
| 56 | sphere | -1026.314 | 15 | 1.560289 |  |
| 57 | sphere | 134.041 | 12.672 | air |  |
| 58 | sphere | 177.508 | 43 | 1.560289 |  |
| 59 | sphere | -552.796 | 0.1 | air |  |
| 60 | sphere | 111.087 | 82.051 | 1.501436 |  |
| 61 | sphere | 366.445 | 0.1 | air |  |
| 62 | sphere | 201.556 | 9.977 | 1.501436 |  |
| 63 | sphere | infinity | 15 | air |  |
| 64 | sphere | infinity |  |  | image |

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
- Index: not printed. 1.560289 for quartz glass and 1.501436 for calcium fluoride at 193.3 nm are
  used.
- Field: a slit of 26 x 9 mm at the image.
- Straight drawing: the patent folds the light with a flat mirror. The table is drawn straight, and
  lenses before the concave mirror are listed twice because the light passes them twice.
- With NA 0.7 the path difference on the axis is 0.76 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
