# Lens with mirror for 157 nm wafer scanners, NA 0.65, embodiment 1

- lens: US6707616B1/embodiment-1
- source: US6707616B1
- example: Embodiment 1, Table 1, in text.md
- type: lithography lens
- elements: 16
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.65
- wavelength_um: 0.1576
- reading: AI

## Description

A projection lens by Nikon that copies the mask onto the wafer four times smaller, with the light of
a fluorine laser. The light passes a group of four lenses, a concave mirror and the same four lenses
again. This makes a first picture of the mask, free of color errors. Ten more lenses make the
reduced picture on the wafer. A flat mirror folds the light.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 157.6 nm, the only one of the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 20 from surface 1.
- Stop: surface 33.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 16.4.
- Image: surface 42, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 10 | 1.56 | P1 |
| 2 | sphere | infinity | 95 | air |  |
| 3 | sphere | infinity | -147.362588 | mirror | mirror M1 |
| 4 | sphere | -429.08398 | -30 | 1.56 | L1 |
| 5 | even asphere | -745.13029 | -1.333333 | air |  |
| 6 | sphere | -322.16303 | -40 | 1.56 | L2 |
| 7 | even asphere | -1467.70271 | -167.804804 | air |  |
| 8 | sphere | -1453.48942 | -30 | 1.56 | L3 |
| 9 | even asphere | -499.97211 | -270.398999 | air |  |
| 10 | even asphere | 169.56369 | -24.634368 | 1.56 | L4 |
| 11 | sphere | 1553.82168 | -29.845669 | air |  |
| 12 | sphere | 270.33617 | 29.845669 | mirror | mirror M2 |
| 13 | sphere | 1553.82168 | 24.634368 | 1.56 | L4 |
| 14 | even asphere | 169.56369 | 270.398999 | air |  |
| 15 | even asphere | -499.97211 | 30 | 1.56 | L3 |
| 16 | sphere | -1453.48942 | 167.804804 | air |  |
| 17 | even asphere | -1467.70271 | 40 | 1.56 | L2 |
| 18 | sphere | -322.16303 | 1.333333 | air |  |
| 19 | even asphere | -745.13029 | 30 | 1.56 | L1 |
| 20 | sphere | -429.08398 | 367.362588 | air |  |
| 21 | sphere | 251.44318 | 56 | 1.56 | L5 |
| 22 | even asphere | 331.45187 | 0.1 | air |  |
| 23 | sphere | 242.35691 | 64 | 1.56 | L6 |
| 24 | even asphere | -435.60082 | 41.312455 | air |  |
| 25 | sphere | -383.72254 | 35.2 | 1.56 | L7 |
| 26 | even asphere | 234.88821 | 351.340242 | air |  |
| 27 | even asphere | -368.9681 | 35.2 | 1.56 | L8 |
| 28 | sphere | -213.21187 | 0.1 | air |  |
| 29 | sphere | 222.152 | 38.2144 | 1.56 | L9 |
| 30 | even asphere | 644.25611 | 105.254071 | air |  |
| 31 | sphere | 344.34732 | 34 | 1.56 | L10 |
| 32 | sphere | 670.73134 | 14.613691 | air |  |
| 33 | sphere | infinity | 22.968043 | air | stop |
| 34 | sphere | 194.20796 | 25 | 1.56 | L11 |
| 35 | sphere | 1066.41016 | 39.793405 | air |  |
| 36 | sphere | 269.58088 | 47.757164 | 1.56 | L12 |
| 37 | even asphere | -250.46386 | 1.15177 | air |  |
| 38 | sphere | -252.91748 | 20 | 1.56 | L13 |
| 39 | even asphere | -5180.17804 | 0.684288 | air |  |
| 40 | even asphere | 115.59157 | 52.925003 | 1.56 | L14 |
| 41 | sphere | -306.38001 | 5.00094 | air |  |
| 42 | sphere | infinity |  |  | image |

All lenses are of calcium fluoride. The number is the index at 157.6 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -3.66339E-09 | 4.57313E-14 | 2.05872E-17 | 1.84274E-22 |
| 7 | 0 | 8.46545E-10 | -1.16191E-13 | -1.99473E-17 | -3.41653E-22 |
| 9 | 0 | -9.76158E-09 | -4.15843E-14 | 1.62351E-17 | 4.11877E-22 |
| 10 | 0 | -1.33118E-08 | -3.46654E-13 | -7.81223E-18 | -3.42202E-22 |
| 14 | 0 | -1.33118E-08 | -3.46654E-13 | -7.81223E-18 | -3.42202E-22 |
| 15 | 0 | -9.76158E-09 | -4.15843E-14 | 1.62351E-17 | 4.11877E-22 |
| 17 | 0 | 8.46545E-10 | -1.16191E-13 | -1.99473E-17 | -3.41653E-22 |
| 19 | 0 | -3.66339E-09 | 4.57313E-14 | 2.05872E-17 | 1.84274E-22 |
| 22 | 0 | 7.57965E-09 | -1.01485E-13 | 4.96639E-18 | 1.12498E-23 |
| 24 | 0 | 7.51565E-09 | 3.47171E-13 | -2.22122E-17 | 4.14382E-22 |
| 26 | 0 | 3.30921E-09 | -4.96173E-13 | 6.42966E-17 | -2.15905E-21 |
| 27 | 0 | -7.72938E-09 | -2.92091E-13 | 4.55626E-18 | -1.59769E-22 |
| 30 | 0 | 1.21898E-08 | -2.03227E-13 | 8.38252E-18 | -1.32361E-22 |
| 37 | 0 | 1.0088E-07 | 4.64133E-12 | -2.76297E-15 | 1.86151E-19 |
| 39 | 0 | -2.12613E-08 | -2.22172E-11 | 1.3773E-14 | -1.24632E-18 |
| 40 | 0 | -4.32337E-08 | -7.41893E-12 | 4.88072E-15 | 1.12316E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.0001 | printed | table |
| image | image distance from the last surface |  | 5.00094 | mm | 0.005 | printed | table, distance to the wafer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent office mixes up 3 and 8 in many numbers and has lost minus signs of
  exponents (10^13 instead of 10^-13). Lens group and mirror are passed twice, so many numbers are
  printed twice and show which one is right. The minus signs of the exponents were put back.
- Surface 25: the text has radius -888.72254 and thickness 85.2. They are -383.72254 and 35.2: only
  so the image distance (5.0007, printed 5.00094) and the magnification 1/4 fit.
- Surface 6 and 18: printed as -322.10303 and -322.16303. The second one fits.
- Surface 3: thickness printed without its minus sign. Surface 11 too. Surface 19: radius printed
  without its minus sign, surface 5 has it.
- Surface 22: A4 is printed as 0.767965 x 10^-8 and A6 as plus 0.101485 x 10^-12; surface 26: A10 is
  printed as plus 0.215905 x 10^-20. Right are 0.757965 and minus signs for the other two: only then
  the light comes together, from 540 waves of path difference at the edge of the field to 0.12.
- The flat mirrors stand at 45 degrees in the real lens. They are written here as mirrors square to
  the axis, as in the table.
- Path difference with these numbers: 0.012 waves rms on the axis, 0.013 at 10.5 mm and 0.12 at 17.5
  mm image height.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Field: the text gives an exposed area of 25 x 6.6 mm on the wafer whose near edge is 4 mm away
  from the axis. Its corners are 16.4 mm away from the axis. The table is sharp up to 17.5 mm.
