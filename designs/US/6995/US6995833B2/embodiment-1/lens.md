# Catadioptric lithography lens 1:4 NA 0.87, 157 nm

- lens: US6995833B2/embodiment-1
- source: US6995833B2
- example: embodiment 1, tables 1 and 2 in text.md
- type: lithography, mirrors and lenses
- elements: 31
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.87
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

- Object at a distance of 66.66724 from surface 1.
- Stop: surface 52.
- Numerical aperture at the object 0.2175.
- Field: image heights up to 16.63.
- Image: surface 65, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -133.68441 | 16.4922 | CaF2 |  |
| 2 | sphere | -176.86097 | 1 | air |  |
| 3 | sphere | 40152.36742 | 28.3883 | CaF2 |  |
| 4 | even asphere | -262.56998 | 1 | air |  |
| 5 | sphere | 304.18133 | 38.7108 | CaF2 |  |
| 6 | sphere | 2595.91853 | 43.3624 | air |  |
| 7 | sphere | 149.86892 | 35.3554 | CaF2 |  |
| 8 | sphere | 725.36362 | 1 | air |  |
| 9 | sphere | 111.60486 | 30.5512 | CaF2 |  |
| 10 | sphere | 225.57909 | 75.7732 | air |  |
| 11 | even asphere | -145.37235 | 26.7888 | CaF2 |  |
| 12 | sphere | -347.84702 | 72.337 | air |  |
| 13 | sphere | -155.23428 | 37.0513 | CaF2 |  |
| 14 | sphere | -104.28935 | 3.5719 | air |  |
| 15 | sphere | -384.20581 | 20.1479 | CaF2 |  |
| 16 | sphere | -226.11861 | 9.2686 | air |  |
| 17 | sphere | -6486.16517 | 34.9278 | CaF2 |  |
| 18 | sphere | -233.44088 | 54.9426 | air |  |
| 19 | even asphere | 221.14856 | 28.5564 | CaF2 |  |
| 20 | sphere | 3567.56703 | 453.8015 | air |  |
| 21 | sphere | -107.26122 | 16.1 | CaF2 |  |
| 22 | sphere | -1408.82289 | 21.2216 | air |  |
| 23 | even asphere | -245.17249 | 17.5 | CaF2 |  |
| 24 | sphere | -560.51161 | 37.9482 | air |  |
| 25 | sphere | -186.91693 | -37.9482 | mirror | concave mirror |
| 26 | sphere | -560.51161 | -17.5 | CaF2 |  |
| 27 | even asphere | -245.17249 | -21.2216 | air |  |
| 28 | sphere | -1408.82289 | -16.1 | CaF2 |  |
| 29 | sphere | -107.26122 | -341.564 | air |  |
| 30 | sphere | infinity | 118.8766 | mirror | folding mirror |
| 31 | sphere | 28269.67935 | 37.2951 | CaF2 |  |
| 32 | even asphere | -260.69754 | 85.6452 | air |  |
| 33 | sphere | 603.70825 | 38.7256 | CaF2 |  |
| 34 | sphere | 1550.78416 | 88.2285 | air |  |
| 35 | sphere | 323.96085 | 28.4041 | CaF2 |  |
| 36 | sphere | 467.10275 | 107.5 | air |  |
| 37 | sphere | infinity | -127.5 | mirror | folding mirror |
| 38 | sphere | -166.2 | -27.8878 | CaF2 |  |
| 39 | sphere | -222.01681 | -94.8953 | air |  |
| 40 | sphere | 671.87167 | -12 | CaF2 |  |
| 41 | even asphere | -327.37247 | -38.8989 | air |  |
| 42 | sphere | 292.12997 | -12 | CaF2 |  |
| 43 | sphere | 332.22311 | -23.5775 | air |  |
| 44 | sphere | -288.75199 | -15 | CaF2 |  |
| 45 | even asphere | -283.66214 | -10.3955 | air |  |
| 46 | sphere | -328.80134 | -31.7717 | CaF2 |  |
| 47 | sphere | -911.33723 | -1.1164 | air |  |
| 48 | even asphere | -280.71048 | -36.655 | CaF2 |  |
| 49 | sphere | 10234.62621 | -25.4716 | air |  |
| 50 | sphere | 312.01876 | -20 | CaF2 |  |
| 51 | sphere | 1519.79239 | -1 | air |  |
| 52 | sphere | infinity | -0.5 | air | aperture stop |
| 53 | sphere | -883.83306 | -34.1611 | CaF2 |  |
| 54 | even asphere | 294.2657 | -51.7603 | air |  |
| 55 | sphere | -185.02976 | -37.0372 | CaF2 |  |
| 56 | sphere | -456.62551 | -2.1268 | air |  |
| 57 | even asphere | -169.81101 | -40 | CaF2 |  |
| 58 | sphere | 3315.28275 | -1.6412 | air |  |
| 59 | sphere | -150.38112 | -31.0069 | CaF2 |  |
| 60 | even asphere | -573.81669 | -7.7263 | air |  |
| 61 | sphere | -485.70987 | -15.0415 | CaF2 |  |
| 62 | sphere | -451.90906 | -1.2721 | air |  |
| 63 | sphere | -285.56465 | -35.9881 | CaF2 |  |
| 64 | sphere | infinity | -8.6534 | air |  |
| 65 | sphere | infinity |  |  | image |

Materials: the indices are CaF2 1.56 at 157.6 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 1.96154 | 1.404161E-08 | 8.030221E-13 | 3.806993E-17 | -4.176179E-21 | 6.584084E-25 | -4.401956E-29 | 1.324219E-33 |
| 11 | 0.2103299 | 5.048392E-08 | 6.467869E-11 | 8.462532E-15 | -2.133698E-17 | 1.769683E-20 | -7.986914E-24 | 1.41696E-27 |
| 19 | 0.8005109 | -1.715298E-08 | -3.758478E-13 | -8.165751E-18 | -4.811791E-22 | 2.941307E-26 | -2.562396E-30 | 5.352903E-35 |
| 23 | -0.04415435 | 3.999345E-08 | 5.826131E-13 | -6.218149E-17 | -3.118791E-22 | 4.394162E-25 | -5.78179E-29 | 2.265698E-33 |
| 27 | -0.04415435 | 3.999345E-08 | 5.826131E-13 | -6.218149E-17 | -3.118791E-22 | 4.394162E-25 | -5.78179E-29 | 2.265698E-33 |
| 32 | -0.4487673 | 8.587036E-10 | 1.706931E-14 | -2.0687E-18 | 3.167229E-22 | -2.830102E-26 | 1.343394E-30 | -2.715699E-35 |
| 41 | 1.622021 | -2.827005E-08 | 3.130594E-13 | -1.951319E-17 | -1.706913E-23 | 1.167358E-25 | 1.010568E-30 | 3.276339E-35 |
| 45 | 0.8322689 | -1.346285E-08 | -1.417753E-12 | 7.11099E-17 | 2.559912E-21 | -2.119161E-25 | 8.637876E-30 | -3.958428E-34 |
| 48 | 0.8868436 | -4.598919E-09 | -1.235447E-12 | 2.868212E-17 | 4.806642E-21 | -3.256858E-25 | 1.227283E-29 | -9.230396E-35 |
| 54 | -1.193684 | -2.750081E-08 | -1.844248E-13 | 8.570097E-18 | 4.340422E-22 | -5.867972E-26 | 1.136109E-29 | -4.445214E-34 |
| 57 | -0.2577368 | 1.00044E-08 | 1.927015E-12 | -9.095342E-18 | 6.6467E-21 | -3.779579E-25 | 1.48548E-29 | -6.678406E-34 |
| 60 | 0.8979579 | -7.499728E-09 | -3.707694E-12 | 7.81033E-16 | -7.166197E-20 | 2.255733E-24 | 8.825106E-29 | -1.488612E-32 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.25 |  | 0.001 | printed | table 1 in text.md |
| bf | paraxial image from the last surface of the table |  | -8.6534 | mm | 0.004 | printed | table 2 in text.md |

## Printed but not compared

- Distance from object to image in the folded machine L = 1483 mm, and the powers and ratios above
  the table.
- The curves of the lateral aberrations.

## Notes

- The path difference on the axis stays below a tenth of a wave at the full aperture. One wrong
  digit would give hundreds of waves, so the whole table is right.
- The two folding mirrors (FM1 and FM2) stand at 45 degrees in the machine. As in the patent, they
  are flat mirrors on one straight axis here.
- Surfaces next to the concave mirror appear twice, because the light passes these lenses on the way
  there and back.
- The printed field at the wafer lies between 4.25 and 16.63 mm from the axis, a rectangle of at
  least 26 x 6 mm.
- US7053986B2 has the same table.
- The patent prints the numerical aperture at the wafer, 0.87. At the reticle it is 4 times smaller.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Aperture: the patent gives the numerical aperture at the image, 0.87. At the object it is
  smaller by the magnification.
