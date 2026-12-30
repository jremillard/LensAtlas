# Lithography lens for 157 nm with four mirrors, 4 times smaller, NA 0.845

- lens: US7030965B2/table-8
- source: US7030965B2
- example: Eighth embodiment, Table (8), FIG. 20, in text.md
- type: lithography, mirrors and lenses
- elements: 27
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.845
- wavelength_um: 0.1576
- reading: AI

## Description

A lens with mirrors for making chips, by Nikon, for the light of the fluorine laser. Two parts with
two concave mirrors each keep the colors together, and a third part of lenses makes the small image.
All 23 lenses are of calcium fluoride and stand on one straight axis; 7 surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 157.6 nm, the wavelength of the patent: CaF2 1.56.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 64.644427 from surface 1.
- Stop: 18.9 behind surface 40, calculated.
- Numerical aperture at the object 0.21125.
- Field: image heights up to 18.
- Image: surface 55, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 567.00647 | 29.774149 | CaF2 |  |
| 2 | sphere | -305.96356 | 215.805682 | air |  |
| 3 | sphere | -375.35826 | -185.805682 | mirror | concave mirror |
| 4 | sphere | -1771.14235 | 215.805682 | mirror | convex mirror |
| 5 | sphere | 1046.06672 | 43.621058 | CaF2 |  |
| 6 | sphere | -403.21536 | 1 | air |  |
| 7 | sphere | 421.6951 | 45.55819 | CaF2 |  |
| 8 | even asphere | -640.00612 | 490.635779 | air |  |
| 9 | sphere | -305.40131 | 10 | CaF2 |  |
| 10 | sphere | -663.42492 | 1 | air |  |
| 11 | sphere | -681.00059 | -1 | mirror | concave mirror |
| 12 | sphere | -663.42492 | -10 | CaF2 |  |
| 13 | sphere | -305.40131 | -433.3528 | air |  |
| 14 | sphere | 163.68529 | -12.344063 | CaF2 |  |
| 15 | sphere | 526.44415 | -14.938916 | air |  |
| 16 | sphere | 294.23457 | 14.938916 | mirror | concave mirror |
| 17 | sphere | 526.44415 | 12.344063 | CaF2 |  |
| 18 | sphere | 163.68529 | 474.3528 | air |  |
| 19 | even asphere | -742.11875 | 26.894368 | CaF2 |  |
| 20 | sphere | -266.21012 | 1 | air |  |
| 21 | sphere | -400 | 15 | CaF2 |  |
| 22 | sphere | -534.63536 | 1 | air |  |
| 23 | sphere | 184.35678 | 20 | CaF2 |  |
| 24 | sphere | 153.88212 | 10 | air |  |
| 25 | sphere | 168.881 | 50 | CaF2 |  |
| 26 | sphere | -1758.10942 | 10 | air |  |
| 27 | sphere | 235.07511 | 20 | CaF2 |  |
| 28 | even asphere | 189.46638 | 163.801245 | air |  |
| 29 | sphere | -2896.25856 | 20 | CaF2 |  |
| 30 | sphere | 124.658 | 29.898504 | air |  |
| 31 | sphere | -242.21131 | 17.005799 | CaF2 |  |
| 32 | sphere | -357.22247 | 1 | air |  |
| 33 | sphere | 192.53113 | 25 | CaF2 |  |
| 34 | even asphere | 412.29894 | 8.987693 | air |  |
| 35 | sphere | 152.52351 | 53.177839 | CaF2 |  |
| 36 | sphere | -296.92089 | 10 | air |  |
| 37 | sphere | -316.87875 | 15 | CaF2 |  |
| 38 | sphere | -219.63445 | 3.105791 | air |  |
| 39 | sphere | -194.61097 | 20 | CaF2 |  |
| 40 | sphere | -271.06241 | 20.333056 | air |  |
| 41 | even asphere | -523.95508 | 16 | CaF2 |  |
| 42 | sphere | -1588.24429 | 1 | air |  |
| 43 | sphere | 255.6107 | 18.833104 | CaF2 |  |
| 44 | sphere | 1097.97464 | 5 | air |  |
| 45 | sphere | 151.1479 | 42.445707 | CaF2 |  |
| 46 | even asphere | -331.45182 | 8.725261 | air |  |
| 47 | sphere | -170.85207 | 15 | CaF2 |  |
| 48 | sphere | -227.87568 | 1 | air |  |
| 49 | sphere | 112.98983 | 21.658527 | CaF2 |  |
| 50 | even asphere | 277.63494 | 1 | air |  |
| 51 | sphere | 85.928 | 24.591365 | CaF2 |  |
| 52 | sphere | 235.86682 | 4 | air |  |
| 53 | sphere | 137.24923 | 31.502456 | CaF2 |  |
| 54 | sphere | 1707.9536 | 6 | air |  |
| 55 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.56. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 1.15614E-08 | -8.98054E-14 | 5.86813E-19 | 1.89867E-24 |
| 19 | 0 | 1.28999E-08 | -4.45747E-13 | 5.42677E-18 | -3.02494E-23 |
| 28 | 0 | 5.35059E-08 | 1.32973E-12 | 7.50691E-17 | 6.29454E-21 |
| 34 | 0 | 8.87048E-08 | 1.17209E-12 | -4.16125E-17 | -3.8253E-21 |
| 41 | 0 | -1.13856E-07 | -5.16355E-12 | -2.21902E-16 | -9.28183E-21 |
| 46 | 0 | -8.2428E-08 | 9.98838E-12 | -4.26713E-16 | 1.70015E-21 |
| 50 | 0 | 1.59085E-07 | -4.78787E-12 | 1.66305E-15 | -8.24509E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.845 |  | 0.0084 | printed | text |
| image | paraxial image behind the last surface of the table |  | 6 | mm | 0.01 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent does not print where it is in this lens. In the lenses where the table names it,
  the stop lies so that the side of the wafer is telecentric, to a few millimeters. A ray that
  arrives parallel to the axis was traced back from the wafer. It crosses the axis 18.9 mm behind
  surface 40, so the stop is taken there.
- The light makes two images on the way, near the field lenses between the three parts. The four
  mirrors have a hole or are cut off beside the axis; the table does not show this. A narrow
  rectangle of 22 x 4 mm beside the axis is used, so that no mirror shades the light in the middle.
- Aperture: the numerical aperture 0.845 at the image is printed. The one at the object is this
  times the magnification.
- Field: the text gives this greatest image height.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
