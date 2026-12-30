# Lithography lens with a concave mirror, 157 nm, NA 0.85, table 1

- lens: US7046459B1/table-1
- source: US7046459B1
- example: Tables 1 and 2, in text.md
- type: lithography, mirrors and lenses
- elements: 27
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.85
- wavelength_um: 0.15763
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 157 nm, by Carl Zeiss, from the patent
"Catadioptric reduction lens". Two plane mirrors send the light to a concave mirror and on to a
second part of lenses. A picture is made in between. All lenses are of calcium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 157.6 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 38 from surface 1.
- Stop: surface 42.
- Numerical aperture at the object 0.2125.
- Field: image heights up to 13.29.
- Image: surface 57, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air |  |
| 2 | sphere | infinity | 10 | 1.55840983 |  |
| 3 | sphere | infinity | 70 | air |  |
| 4 | sphere | infinity | 0 | mirror | plane mirror |
| 5 | sphere | infinity | -133.311965036 | air |  |
| 6 | sphere | -307.940299125 | -40.010654384 | 1.55840983 |  |
| 7 | sphere | 2164.406690397 | -195.915749648 | air |  |
| 8 | sphere | 1145.772727578 | -12 | 1.55840983 |  |
| 9 | even asphere | 41542.65473859 | -215.304123546 | air |  |
| 10 | sphere | 214.51203593 | -15 | 1.55840983 |  |
| 11 | even asphere | 638.575655074 | -14.54021499 | air |  |
| 12 | sphere | 290.361263174 | -15 | 1.55840983 |  |
| 13 | sphere | 1670.47734788 | -36.475841937 | air |  |
| 14 | sphere | 263.711286197 | 36.475841937 | mirror | concave mirror |
| 15 | sphere | 1670.47734788 | 15 | 1.55840983 |  |
| 16 | sphere | 290.361263174 | 14.54021499 | air |  |
| 17 | even asphere | 638.575655074 | 15 | 1.55840983 |  |
| 18 | sphere | 214.51203593 | 215.304123546 | air |  |
| 19 | even asphere | 41542.65473859 | 12 | 1.55840983 |  |
| 20 | sphere | 1145.772727578 | 195.915749648 | air |  |
| 21 | sphere | 2164.406690397 | 40.010654384 | 1.55840983 |  |
| 22 | sphere | -307.940299125 | 93.50262823 | air |  |
| 23 | sphere | infinity | 69.612797634 | air |  |
| 24 | even asphere | 1152.329519196 | 12 | 1.55840983 |  |
| 25 | sphere | 37135.535790532 | 40 | air |  |
| 26 | sphere | infinity | 0 | mirror | plane mirror |
| 27 | sphere | infinity | -89.999998581 | air |  |
| 28 | sphere | 2156.183282825 | -25.386985155 | 1.55840983 |  |
| 29 | even asphere | 310.094832031 | -259.976714689 | air |  |
| 30 | sphere | -205.073062207 | -30.903153505 | 1.55840983 |  |
| 31 | sphere | -737.012672355 | -35.657520149 | air |  |
| 32 | sphere | 277.616131847 | -12 | 1.55840983 |  |
| 33 | sphere | -1658.836653991 | -26.500800278 | air |  |
| 34 | even asphere | -389.548253377 | -13 | 1.55840983 |  |
| 35 | sphere | -178.427332142 | -20.336884736 | air |  |
| 36 | sphere | -330.383013064 | -34.100704348 | 1.55840983 |  |
| 37 | sphere | 636.434463774 | -1.042691066 | air |  |
| 38 | even asphere | -231.491669033 | -12 | 1.55840983 |  |
| 39 | sphere | -171.20862768 | -35.085018746 | air |  |
| 40 | sphere | -237.35251607 | -46.296854768 | 1.55840983 |  |
| 41 | sphere | 525.594192625 | 10.471286228 | air |  |
| 42 | sphere | infinity | -20.47127766 | air | stop |
| 43 | sphere | -320.60577939 | -22.831866975 | 1.55840983 |  |
| 44 | sphere | -1241.212850974 | -13.263059881 | air |  |
| 45 | even asphere | 950.168279048 | -12 | 1.55840983 |  |
| 46 | sphere | -188.79378866 | -10.065462837 | air |  |
| 47 | sphere | -242.760094815 | -56.464342346 | 1.55840983 |  |
| 48 | sphere | 239.20474018 | -1.003339064 | air |  |
| 49 | sphere | -116.944314609 | -48.054288185 | 1.55840983 |  |
| 50 | sphere | -284.614493009 | -5.5241666 | air |  |
| 51 | sphere | -132.301445843 | -32.584430855 | 1.55840983 |  |
| 52 | sphere | -255.196011037 | -4.127263055 | air |  |
| 53 | even asphere | -196.624047651 | -25.756004138 | 1.55840983 |  |
| 54 | sphere | 4472.857045451 | -0.999991279 | air |  |
| 55 | sphere | infinity | -10 | 1.55840983 |  |
| 56 | sphere | infinity | -7.999714605 | air |  |
| 57 | sphere | infinity |  |  | image |

The number in the material column is the index at 157.6 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | 0 | -5.35990725E-09 | 8.44322708E-14 | 2.04970926E-18 | -2.00002983E-22 | -8.61860605E-29 |
| 11 | 0 | 1.06206195E-08 | -1.66814986E-13 | 2.0784643E-18 | 9.38453692E-24 | -7.344456E-27 |
| 17 | 0 | 1.06206195E-08 | -1.66814986E-13 | 2.0784643E-18 | 9.38453692E-24 | -7.344456E-27 |
| 19 | 0 | -5.35990725E-09 | 8.44322708E-14 | 2.04970926E-18 | -2.00002983E-22 | -8.61860605E-29 |
| 24 | 0 | -2.09703881E-08 | -3.00964102E-13 | -7.85956301E-18 | 3.7753421E-22 | -4.16803411E-26 |
| 29 | 0 | 1.01304008E-08 | 5.6024823E-14 | -2.35953956E-19 | 6.4400115E-23 | -1.13567886E-27 |
| 34 | 0 | 1.84766728E-08 | -7.50327625E-13 | 1.51307426E-17 | -3.31183639E-22 | 3.78632903E-26 |
| 38 | 0 | 9.32700652E-09 | 2.90350425E-13 | -4.6303714E-19 | -8.96846736E-23 | -5.17089383E-26 |
| 45 | 0 | 1.02561382E-08 | -5.37511892E-13 | 3.06057844E-17 | -1.3795672E-21 | 4.83355612E-26 |
| 53 | 0 | 7.54615362E-08 | 9.85610968E-12 | 1.28822999E-15 | -2.55342679E-19 | 3.58082167E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.85. The one at the object is
  calculated with the magnification.
- Misprints: the patent prints the index 1.56840983 for surface 53 (all other lenses have
  1.55840983) and 1.01304008e-005 for C1 of surface 29. With 1.55840983 and e-008 the light on the
  axis meets in one point. The sign of C4 of surface 53 is printed as plus. Only with minus does the
  path difference fall from 0.9 to 0.02 of a wavelength. All three are used.
- Field: 26 mm x 5.5 mm on the wafer. Half the diagonal is 13.29 mm.
- Straight drawing: the patent folds the light with plane mirrors. The table is drawn straight, so
  they are plane mirror rows without the angle.
- Stop: neither text nor table marks it. Surface 42 is a plane without glass in the second part,
  where the light beam is widest, so it is taken.
- With this correction the path difference on the axis at NA 0.85 is 0.02 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
