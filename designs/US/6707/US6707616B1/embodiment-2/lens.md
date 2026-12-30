# Lens with mirror for 157 nm wafer scanners, NA 0.65, embodiment 2

- lens: US6707616B1/embodiment-2
- source: US6707616B1
- example: Embodiment 2, Table 2, in text.md
- type: lithography lens
- elements: 17
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.65
- wavelength_um: 0.156
- reading: AI

## Description

A projection lens by Nikon that copies the mask onto the wafer four times smaller, with the light of
a fluorine laser. The light passes a group of five lenses, a concave mirror and the same lenses
again. This makes a first picture of the mask, free of color errors. Ten more lenses make the
reduced picture on the wafer. A flat mirror folds the light.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 156 nm, the only one of the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 20 from surface 1.
- Stop: surface 39.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 16.4.
- Image: surface 46, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 10 | 1.56 | P1 |
| 2 | sphere | infinity | 95 | air |  |
| 3 | sphere | infinity | -149.71733 | mirror | mirror M1 |
| 4 | sphere | -682.92265 | -30 | 1.56 | L1 |
| 5 | even asphere | -588.26859 | -1.333333 | air |  |
| 6 | sphere | -430.94316 | -40 | 1.56 | L2 |
| 7 | even asphere | 1484.17685 | -150.777176 | air |  |
| 8 | sphere | -267.06519 | -30 | 1.56 | L3 |
| 9 | even asphere | -264.72399 | -271.80338 | air |  |
| 10 | even asphere | 280.88127 | -40 | 1.56 | L4 |
| 11 | sphere | 430.96701 | -47.25952 | air |  |
| 12 | even asphere | 173.49424 | -24.634368 | 1.56 | L5 |
| 13 | sphere | 875.59639 | -23.962719 | air |  |
| 14 | sphere | 283.82726 | 23.962719 | mirror | mirror M2 |
| 15 | sphere | 875.59639 | 24.634368 | 1.56 | L5 |
| 16 | even asphere | 173.49424 | 47.25952 | air |  |
| 17 | sphere | 430.96701 | 40 | 1.56 | L4 |
| 18 | even asphere | 280.88127 | 271.80338 | air |  |
| 19 | even asphere | -264.72399 | 30 | 1.56 | L3 |
| 20 | sphere | -267.06519 | 150.777176 | air |  |
| 21 | even asphere | 1484.17685 | 40 | 1.56 | L2 |
| 22 | sphere | -430.94316 | 1.333333 | air |  |
| 23 | even asphere | -588.26859 | 30 | 1.56 | L1 |
| 24 | sphere | -682.92265 | 369.71733 | air |  |
| 25 | sphere | 238.57662 | 60 | 1.56 | L6 |
| 26 | even asphere | -1018.49483 | 0.1 | air |  |
| 27 | sphere | 537.43794 | 60 | 1.56 | L7 |
| 28 | even asphere | -1553.84088 | 5.862119 | air |  |
| 29 | sphere | -871.09012 | 33.333333 | 1.56 | L8 |
| 30 | even asphere | 889.60239 | 20.20585 | air |  |
| 31 | sphere | -485.37887 | 35.2 | 1.56 | L9 |
| 32 | even asphere | 370.2558 | 345.89097 | air |  |
| 33 | even asphere | -374.83682 | 35.2 | 1.56 | L10 |
| 34 | sphere | -212.27674 | 0.1 | air |  |
| 35 | sphere | 252.25212 | 34.2144 | 1.56 | L11 |
| 36 | even asphere | 1101.27714 | 41.001563 | air |  |
| 37 | sphere | 158.00018 | 43.110144 | 1.56 | L12 |
| 38 | even asphere | 426.66235 | 11.751647 | air |  |
| 39 | sphere | infinity | 71.207488 | air | stop |
| 40 | sphere | 261.87894 | 49.757164 | 1.56 | L13 |
| 41 | even asphere | 129.89231 | 5.696443 | air |  |
| 42 | sphere | 111.81396 | 20 | 1.56 | L14 |
| 43 | even asphere | -713.41458 | 0.684288 | air |  |
| 44 | even asphere | 139.86748 | 53.916336 | 1.56 | L15 |
| 45 | sphere | -390.6954 | 5 | air |  |
| 46 | sphere | infinity |  |  | image |

All lenses are of calcium fluoride. The number is the index at 156 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -2.31151E-09 | -1.07657E-13 | 6.79561E-18 | 2.00076E-22 |
| 7 | 0 | 2.08708E-09 | 1.0152E-13 | -9.36224E-18 | -1.0908E-22 |
| 9 | 0 | -5.96956E-09 | -8.04409E-14 | 5.94035E-18 | -5.11225E-23 |
| 10 | 0 | -2.70202E-09 | -1.6565E-13 | -3.19705E-18 | -7.22147E-22 |
| 12 | 0 | -8.96367E-09 | -1.12007E-13 | -3.76263E-19 | 2.05581E-23 |
| 16 | 0 | -8.96367E-09 | -1.12007E-13 | -3.76263E-19 | 2.05581E-23 |
| 18 | 0 | -2.70202E-09 | -1.6565E-13 | -3.19705E-18 | -7.22147E-22 |
| 19 | 0 | -5.96956E-09 | -8.04409E-14 | 5.94035E-18 | -5.11225E-23 |
| 21 | 0 | 2.08708E-09 | 1.0152E-13 | -9.36224E-18 | -1.0908E-22 |
| 23 | 0 | -2.31151E-09 | -1.07657E-13 | 6.79561E-18 | 2.00076E-22 |
| 26 | 0 | -1.61303E-09 | -1.32885E-14 | 1.1223E-17 | -2.79049E-22 |
| 28 | 0 | 1.78392E-09 | 4.84443E-14 | -3.85332E-17 | 1.35532E-21 |
| 30 | 0 | 2.52762E-08 | 5.92624E-13 | 1.46825E-17 | -1.27357E-21 |
| 32 | 0 | -4.27239E-09 | -2.52857E-13 | 6.11208E-17 | 1.98023E-22 |
| 33 | 0 | -7.13446E-09 | -3.58473E-13 | 9.76519E-18 | -1.44877E-22 |
| 36 | 0 | 8.1361E-09 | -5.19537E-13 | 1.03493E-17 | 4.52136E-23 |
| 38 | 0 | 2.02344E-08 | 4.8699E-13 | -7.09243E-18 | 1.98192E-22 |
| 41 | 0 | 3.79939E-08 | 2.4817E-11 | 2.78364E-15 | 2.21665E-19 |
| 43 | 0 | -1.42506E-08 | -1.28262E-12 | 5.98993E-16 | 7.79998E-20 |
| 44 | 0 | -9.2148E-08 | 1.75784E-11 | 5.73035E-15 | 7.03403E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.0001 | printed | table |
| image | image distance from the last surface |  | 5 | mm | 0.005 | printed | table, distance to the wafer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent office mixes up 3 and 8 in many numbers and has lost minus signs of
  exponents (10^13 instead of 10^-13). Lens group and mirror are passed twice, so many numbers are
  printed twice and show which one is right. The minus signs of the exponents were put back.
- Surface 37: the text has thickness 48.110144. It is 43.110144: with it the image distance is
  4.99997 (printed 5), the magnification 0.250000 and the path difference 0.004 waves, all at once.
- The aspheric terms of surface 10 belong to surface 18 on the way back, printed is 15.
- The wavelength of the table is 156 nm, the curves and the text say 157.6 nm. The index is 1.56 for
  both.
- The flat mirrors stand at 45 degrees in the real lens. They are written here as mirrors square to
  the axis, as in the table.
- Path difference with these numbers: 0.0035 waves rms on the axis, 0.041 at 10.5 mm and 0.21 at
  17.5 mm image height.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Field: the text gives an exposed area of 25 x 6.6 mm on the wafer whose near edge is 4 mm away
  from the axis. Its corners are 16.4 mm away from the axis. The table is sharp up to 17.5 mm.
