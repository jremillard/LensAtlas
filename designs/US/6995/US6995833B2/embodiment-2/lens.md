# Catadioptric lithography lens 1:4 NA 0.86, 157 nm

- lens: US6995833B2/embodiment-2
- source: US6995833B2
- example: embodiment 2, tables 3 and 4 in text.md
- type: lithography, mirrors and lenses
- elements: 33
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.86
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

- Object at a distance of 66.47419 from surface 1.
- Stop: surface 56.
- Numerical aperture at the object 0.215.
- Field: image heights up to 16.5.
- Image: surface 73, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -129.17614 | 24.3969 | CaF2 |  |
| 2 | sphere | -213.72493 | 1 | air |  |
| 3 | sphere | 17365.08332 | 39.9991 | CaF2 |  |
| 4 | even asphere | -282.45825 | 1 | air |  |
| 5 | sphere | 616.79913 | 21.05 | CaF2 |  |
| 6 | sphere | -2051.41465 | 7.352 | air |  |
| 7 | sphere | 289.03662 | 38.6851 | CaF2 |  |
| 8 | sphere | -605.30585 | 1 | air |  |
| 9 | sphere | 114.03499 | 32.1762 | CaF2 |  |
| 10 | sphere | 194.16463 | 122.3254 | air |  |
| 11 | even asphere | -130.03729 | 16.9217 | CaF2 |  |
| 12 | sphere | -171.79452 | 77.2284 | air |  |
| 13 | sphere | -201.88977 | 27.2402 | CaF2 |  |
| 14 | sphere | -125.00721 | 1.0062 | air |  |
| 15 | sphere | -417.78802 | 24.8673 | CaF2 |  |
| 16 | sphere | -189.96485 | 1 | air |  |
| 17 | sphere | -1050.78678 | 26.9836 | CaF2 |  |
| 18 | sphere | -233.5661 | 66.8855 | air |  |
| 19 | even asphere | 230.70172 | 36.333 | CaF2 |  |
| 20 | sphere | -1406.08059 | 336.9103 | air |  |
| 21 | sphere | 1507.82954 | 30 | CaF2 |  |
| 22 | sphere | -439.137 | 14.6178 | air |  |
| 23 | sphere | -190.8528 | 15 | CaF2 |  |
| 24 | sphere | -576.04971 | 49.8868 | air |  |
| 25 | sphere | -113.37985 | 16.1 | CaF2 |  |
| 26 | sphere | -2506.00202 | 19.8946 | air |  |
| 27 | even asphere | -278.23408 | 17.5 | CaF2 |  |
| 28 | sphere | -650.19849 | 36.56 | air |  |
| 29 | sphere | -183.8004 | -36.56 | mirror | concave mirror |
| 30 | sphere | -650.19849 | -17.5 | CaF2 |  |
| 31 | even asphere | -278.23408 | -19.8946 | air |  |
| 32 | sphere | -2506.00202 | -16.1 | CaF2 |  |
| 33 | sphere | -113.37985 | -49.8868 | air |  |
| 34 | sphere | -576.04971 | -15 | CaF2 |  |
| 35 | sphere | -190.8528 | -14.6178 | air |  |
| 36 | sphere | -439.137 | -30 | CaF2 |  |
| 37 | sphere | 1507.82954 | -237.3715 | air |  |
| 38 | sphere | infinity | 131.4229 | mirror | folding mirror |
| 39 | sphere | 3074.12074 | 29.6707 | CaF2 |  |
| 40 | even asphere | -276.47467 | 88.7346 | air |  |
| 41 | sphere | 437.72169 | 37.7062 | CaF2 |  |
| 42 | sphere | -9146.00679 | 181.5882 | air |  |
| 43 | sphere | infinity | -119.65 | mirror | folding mirror |
| 44 | sphere | -151.47795 | -32.6687 | CaF2 |  |
| 45 | sphere | -163.39654 | -57.2588 | air |  |
| 46 | sphere | 389.07431 | -12 | CaF2 |  |
| 47 | even asphere | -405.49505 | -60.147 | air |  |
| 48 | sphere | -231.69736 | -15 | CaF2 |  |
| 49 | even asphere | -259.39566 | -14.5276 | air |  |
| 50 | sphere | -368.66999 | -27.9408 | CaF2 |  |
| 51 | sphere | -1547.15886 | -4.458 | air |  |
| 52 | even asphere | -502.71539 | -37.791 | CaF2 |  |
| 53 | sphere | 543.49967 | -12.0264 | air |  |
| 54 | sphere | 314.64941 | -20 | CaF2 |  |
| 55 | sphere | 581.64819 | -2.2522 | air |  |
| 56 | sphere | infinity | -2.0078 | air | aperture stop |
| 57 | sphere | -530.80806 | -37.3755 | CaF2 |  |
| 58 | even asphere | 531.27927 | -1.8289 | air |  |
| 59 | sphere | -567.39397 | -20 | CaF2 |  |
| 60 | sphere | -274.01057 | -20.5516 | air |  |
| 61 | sphere | -228.67774 | -26.9691 | CaF2 |  |
| 62 | sphere | -608.77802 | -1.052 | air |  |
| 63 | sphere | -189.94931 | -29.6096 | CaF2 |  |
| 64 | sphere | -391.16728 | -1 | air |  |
| 65 | even asphere | -192.42317 | -29.1009 | CaF2 |  |
| 66 | sphere | -740.67335 | -1.3507 | air |  |
| 67 | sphere | -176.78886 | -29.0854 | CaF2 |  |
| 68 | even asphere | -625.819 | -1.8665 | air |  |
| 69 | sphere | -197.56994 | -23.2371 | CaF2 |  |
| 70 | sphere | -811.53509 | -14.8718 | air |  |
| 71 | sphere | -348.55221 | -29.5588 | CaF2 |  |
| 72 | sphere | infinity | -6.3487 | air |  |
| 73 | sphere | infinity |  |  | image |

Materials: the indices are CaF2 1.56 at 157.6 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 1.65437 | 1.359932E-08 | 7.013095E-13 | 9.683493E-18 | 5.396764E-22 | -2.961815E-26 | 3.025455E-30 | -8.053385E-35 |
| 11 | 0.534747 | 1.614393E-07 | 4.214306E-11 | 6.602445E-15 | -9.101695E-18 | 6.880629E-21 | -2.948824E-24 | 4.790076E-28 |
| 19 | 0.6870009 | -1.618277E-08 | -2.710472E-13 | -1.343896E-17 | 1.690052E-21 | -2.514793E-25 | 1.811661E-29 | -5.538095E-34 |
| 27 | -0.1816739 | 4.375983E-08 | 2.58775E-13 | -5.443843E-17 | 7.62401E-22 | 2.79148E-25 | -2.76262E-29 | 8.897952E-34 |
| 31 | -0.1816739 | 4.375983E-08 | 2.58775E-13 | -5.443843E-17 | 7.62401E-22 | 2.79148E-25 | -2.76262E-29 | 8.897952E-34 |
| 40 | 0.4090856 | 5.735444E-09 | 8.018404E-14 | 3.987878E-18 | -6.356746E-22 | 7.145321E-26 | -4.073153E-30 | 9.394356E-35 |
| 47 | -1.000254 | -4.201947E-08 | 1.380004E-12 | -3.877263E-17 | -6.026798E-22 | 2.140551E-25 | -9.143022E-30 | 1.212017E-34 |
| 49 | 0.6878693 | -8.397553E-09 | -2.040356E-12 | 7.957418E-17 | 8.849393E-22 | -8.81685E-26 | -4.192565E-31 | 6.173355E-35 |
| 52 | 1.22693 | -4.513526E-09 | -1.19406E-12 | 1.815938E-17 | 5.24639E-21 | -3.191596E-25 | 9.737457E-30 | -4.147263E-35 |
| 58 | -1.444022 | -2.798501E-08 | -1.409895E-13 | 1.861974E-17 | 6.572195E-22 | -1.250157E-25 | 1.06169E-29 | -3.152767E-34 |
| 65 | -0.09742292 | 9.978599E-09 | 1.595418E-12 | -2.23283E-17 | 5.400446E-21 | -3.450916E-25 | 1.054103E-30 | 1.089722E-33 |
| 68 | -0.5727425 | 2.81457E-09 | -2.925075E-12 | 2.741896E-16 | -2.871661E-20 | 2.190636E-24 | -1.947916E-29 | 4.956907E-34 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.25 |  | 0.001 | printed | table 3 in text.md |
| bf | paraxial image from the last surface of the table |  | -6.3487 | mm | 0.004 | printed | table 4 in text.md |

## Printed but not compared

- Distance from object to image in the folded machine L = 1425 mm, and the powers and ratios above
  the table.
- The curves of the lateral aberrations.

## Notes

- The path difference on the axis stays below a tenth of a wave at the full aperture. One wrong
  digit would give hundreds of waves, so the whole table is right.
- The two folding mirrors (FM1 and FM2) stand at 45 degrees in the machine. As in the patent, they
  are flat mirrors on one straight axis here.
- Surfaces next to the concave mirror appear twice, because the light passes these lenses on the way
  there and back.
- The printed field at the wafer lies between 3.25 and 16.5 mm from the axis, a rectangle of at
  least 26 x 6 mm.
- US7053986B2 has the same table.
- The patent prints the numerical aperture at the wafer, 0.86. At the reticle it is 4 times smaller.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Aperture: the patent gives the numerical aperture at the image, 0.86. At the object it is
  smaller by the magnification.
