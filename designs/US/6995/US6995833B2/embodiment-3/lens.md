# Catadioptric lithography lens 1:4 NA 0.865, 157 nm

- lens: US6995833B2/embodiment-3
- source: US6995833B2
- example: embodiment 3, tables 5 and 6 in text.md
- type: lithography, mirrors and lenses
- elements: 34
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.865
- wavelength_um: 0.1576
- reading: AI

## Description

A lens for a chip-making machine (stepper) that prints the pattern of a mask on a silicon wafer, 4
times smaller, by Canon. Lenses make a first intermediate image, a concave mirror with a few lenses
in front of it a second one, and a last lens group the final image. Two flat mirrors fold the light.
The field lies beside the axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 157.6 nm, as printed: CaF2 1.56.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 58.79745 from surface 1.
- Stop: surface 58.
- Numerical aperture at the object 0.21625.
- Field: image heights up to 16.
- Image: surface 75, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -137.23037 | 15.00193 | CaF2 |  |
| 2 | sphere | -194.2738 | 1 | air |  |
| 3 | sphere | 1396.10895 | 22.8627 | CaF2 |  |
| 4 | even asphere | -295.05045 | 1 | air |  |
| 5 | sphere | 303.69332 | 25.88983 | CaF2 |  |
| 6 | sphere | -1498.69823 | 48.24549 | air |  |
| 7 | sphere | -1127.94608 | 23.05739 | CaF2 |  |
| 8 | sphere | -231.32925 | 1 | air |  |
| 9 | sphere | 94.01344 | 31.78943 | CaF2 |  |
| 10 | sphere | 190.69567 | 88.53201 | air |  |
| 11 | even asphere | -116.64786 | 17.85557 | CaF2 |  |
| 12 | sphere | -203.69343 | 88.90402 | air |  |
| 13 | sphere | -183.19491 | 27.74002 | CaF2 |  |
| 14 | sphere | -125 | 1 | air |  |
| 15 | sphere | -469.45311 | 27.81052 | CaF2 |  |
| 16 | sphere | -200 | 1 | air |  |
| 17 | sphere | -1663.9634 | 31.25949 | CaF2 |  |
| 18 | sphere | -249.50027 | 24.61031 | air |  |
| 19 | even asphere | 264.40981 | 32.94576 | CaF2 |  |
| 20 | sphere | -1400 | 104.60952 | air |  |
| 21 | sphere | infinity | -261.36499 | mirror | folding mirror |
| 22 | sphere | -1792.37319 | -30 | CaF2 |  |
| 23 | sphere | 411.0339 | -12.02075 | air |  |
| 24 | sphere | 190 | -15 | CaF2 |  |
| 25 | sphere | 1016.69163 | -54.0146 | air |  |
| 26 | sphere | 110.68223 | -16.1 | CaF2 |  |
| 27 | sphere | 2339.77245 | -20.99972 | air |  |
| 28 | even asphere | 310.99975 | -17.5 | CaF2 |  |
| 29 | sphere | 621.64789 | -37.99994 | air |  |
| 30 | sphere | 183.74571 | 37.99994 | mirror | concave mirror |
| 31 | sphere | 621.64789 | 17.5 | CaF2 |  |
| 32 | even asphere | 310.99975 | 20.99972 | air |  |
| 33 | sphere | 2339.77245 | 16.1 | CaF2 |  |
| 34 | sphere | 110.68223 | 54.0146 | air |  |
| 35 | sphere | 1016.69163 | 15 | CaF2 |  |
| 36 | sphere | 190 | 12.02075 | air |  |
| 37 | sphere | 411.0339 | 30 | CaF2 |  |
| 38 | sphere | -1792.37319 | 261.36499 | air |  |
| 39 | sphere | infinity | -114.36936 | mirror | folding mirror |
| 40 | sphere | -1024.78134 | -32.21631 | CaF2 |  |
| 41 | even asphere | 379.52065 | -1.00326 | air |  |
| 42 | sphere | -664.31702 | -23.21889 | CaF2 |  |
| 43 | sphere | 1793.48644 | -1 | air |  |
| 44 | sphere | -365.50764 | -24.34329 | CaF2 |  |
| 45 | sphere | -1750.56188 | -126.45376 | air |  |
| 46 | sphere | -211.09523 | -16.0865 | CaF2 |  |
| 47 | sphere | -292.69409 | -30.52013 | air |  |
| 48 | sphere | 300 | -12 | CaF2 |  |
| 49 | even asphere | 284.8101 | -36.953 | air |  |
| 50 | sphere | 599.51546 | -12 | CaF2 |  |
| 51 | sphere | -159.12034 | -155.04606 | air |  |
| 52 | sphere | -256.96818 | -12 | CaF2 |  |
| 53 | even asphere | -263.78703 | -15.08132 | air |  |
| 54 | sphere | -524.95792 | -21.37162 | CaF2 |  |
| 55 | sphere | 1538.35443 | -1 | air |  |
| 56 | even asphere | -421.87131 | -28.35593 | CaF2 |  |
| 57 | sphere | 787.79636 | -1 | air |  |
| 58 | sphere | infinity | -19.09358 | air | aperture stop |
| 59 | sphere | 314.97989 | -20 | CaF2 |  |
| 60 | sphere | 747.35429 | -1 | air |  |
| 61 | sphere | -1484.71622 | -26.50339 | CaF2 |  |
| 62 | even asphere | 351.35689 | -1 | air |  |
| 63 | sphere | -239.81108 | -38.83752 | CaF2 |  |
| 64 | sphere | -592.3777 | -1 | air |  |
| 65 | sphere | -206.7214 | -23.5017 | CaF2 |  |
| 66 | sphere | -419.81128 | -1.98004 | air |  |
| 67 | even asphere | -205.60493 | -31.03859 | CaF2 |  |
| 68 | sphere | -2368.00907 | -1.67631 | air |  |
| 69 | sphere | -200 | -28.07583 | CaF2 |  |
| 70 | even asphere | -1772.60064 | -1 | air |  |
| 71 | sphere | -174.2489 | -21.42482 | CaF2 |  |
| 72 | sphere | -414.80896 | -9.26035 | air |  |
| 73 | sphere | -413.95733 | -27.63278 | CaF2 |  |
| 74 | sphere | infinity | -6.27422 | air |  |
| 75 | sphere | infinity |  |  | image |

Materials: the indices are CaF2 1.56 at 157.6 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -0.2924494 | 2.107888E-08 | 1.268052E-12 | 1.816675E-17 | 5.012368E-21 | -5.3859E-25 | 3.987634E-29 | -8.927292E-34 |
| 11 | 0.6045219 | 1.027445E-07 | 8.072805E-11 | 2.325938E-14 | -2.839633E-17 | 2.422684E-20 | -1.200636E-23 | 2.308426E-27 |
| 19 | 0.883723 | -1.306527E-08 | -1.847813E-13 | -4.205543E-18 | 2.221049E-22 | -4.084518E-26 | 2.872768E-30 | -8.367862E-35 |
| 28 | -0.02530848 | -4.351236E-08 | 1.511812E-13 | 4.79733E-17 | -1.176445E-21 | -1.621272E-25 | 2.106678E-29 | -7.679399E-34 |
| 32 | -0.02530848 | -4.351236E-08 | 1.511812E-13 | 4.79733E-17 | -1.176445E-21 | -1.621272E-25 | 2.106678E-29 | -7.679399E-34 |
| 41 | 0.8790216 | -3.393212E-09 | -3.209923E-14 | -9.0889E-19 | 1.092187E-22 | -1.007276E-26 | 4.726463E-31 | -8.890424E-36 |
| 49 | 1.559763 | -3.400099E-08 | 1.164075E-12 | -5.634572E-17 | 1.999855E-21 | -1.245803E-25 | 6.179518E-30 | -1.220993E-34 |
| 53 | 1.049769 | -1.535766E-08 | -1.449177E-12 | 1.038437E-16 | -1.260628E-21 | -2.40379E-27 | 3.695072E-30 | -9.504329E-34 |
| 56 | 1.308923 | -4.452057E-09 | -1.388776E-12 | 4.751164E-17 | 4.830304E-21 | -5.239116E-26 | -4.092669E-31 | 4.125771E-34 |
| 62 | -1.566544 | -2.851229E-08 | -9.726991E-14 | 3.19047E-17 | 1.091326E-21 | 2.748648E-26 | 1.339378E-29 | -8.351081E-34 |
| 67 | -0.04185863 | 7.53666E-09 | 2.042494E-12 | -2.643247E-17 | 6.380862E-21 | -2.485946E-25 | 2.372219E-29 | -3.423708E-33 |
| 70 | 67.34922 | -1.364036E-08 | -2.981043E-12 | 3.897724E-16 | -7.860457E-21 | -4.610599E-24 | 5.777653E-28 | -5.200551E-32 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.25 |  | 0.001 | printed | table 5 in text.md |
| bf | paraxial image from the last surface of the table |  | -6.27422 | mm | 0.004 | printed | table 6 in text.md |

## Printed but not compared

- Distance from object to image in the folded machine L = 1598.23 mm, and the powers and ratios
  above the table.
- The curves of the lateral aberrations.

## Notes

- The path difference on the axis stays below a tenth of a wave at the full aperture. One wrong
  digit would give hundreds of waves, so the whole table is right.
- The two folding mirrors (FM1 and FM2) stand at 45 degrees in the machine. As in the patent, they
  are flat mirrors on one straight axis here.
- Surfaces next to the concave mirror appear twice, because the light passes these lenses on the way
  there and back.
- The printed field at the wafer lies between 2.25 and 16 mm from the axis, a rectangle of at least
  26 x 7 mm.
- US7053986B2 has the same table.
- The patent prints the numerical aperture at the wafer, 0.865. At the reticle it is 4 times
  smaller.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Aperture: the patent gives the numerical aperture at the image, 0.865. At the object it is
  smaller by the magnification.
