# Catadioptric lithography lens 1:4 NA 0.86, 157 nm

- lens: US6995833B2/embodiment-5
- source: US6995833B2
- example: embodiment 5, tables 9 and 10 in text.md
- type: lithography, mirrors and lenses
- elements: 31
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

- Object at a distance of 71.67921 from surface 1.
- Stop: surface 52.
- Numerical aperture at the object 0.215.
- Field: image heights up to 16.5.
- Image: surface 65, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -127.21306 | 17.02064 | CaF2 |  |
| 2 | sphere | -212.4871 | 2.59624 | air |  |
| 3 | sphere | 1083.44021 | 39.43413 | CaF2 |  |
| 4 | even asphere | -300.19315 | 1.46982 | air |  |
| 5 | sphere | 513.70944 | 25.18335 | CaF2 |  |
| 6 | sphere | 66340.17315 | 7.28099 | air |  |
| 7 | sphere | 246.44966 | 42.81141 | CaF2 |  |
| 8 | sphere | -549.40424 | 1.47587 | air |  |
| 9 | sphere | 121.94959 | 32.29197 | CaF2 |  |
| 10 | sphere | 236.73664 | 104.2359 | air |  |
| 11 | even asphere | -114.35256 | 15.00068 | CaF2 |  |
| 12 | sphere | -224.50799 | 69.89493 | air |  |
| 13 | sphere | -197.533 | 35.75587 | CaF2 |  |
| 14 | sphere | -102.75305 | 1.98446 | air |  |
| 15 | sphere | -298.90596 | 15.85839 | CaF2 |  |
| 16 | sphere | -219.2512 | 2.00552 | air |  |
| 17 | sphere | -36165.6955 | 31.11858 | CaF2 |  |
| 18 | sphere | -237.27531 | 4.23596 | air |  |
| 19 | even asphere | 211.2546 | 32.63091 | CaF2 |  |
| 20 | sphere | -1339.0813 | 95.44358 | air |  |
| 21 | sphere | infinity | -314.92653 | mirror | folding mirror |
| 22 | sphere | 105.48551 | -16.1 | CaF2 |  |
| 23 | sphere | 1198.42736 | -19.06661 | air |  |
| 24 | even asphere | 234.07245 | -17.5 | CaF2 |  |
| 25 | sphere | 500.86929 | -36.93303 | air |  |
| 26 | sphere | 178.15802 | 36.93303 | mirror | concave mirror |
| 27 | sphere | 500.86929 | 17.5 | CaF2 |  |
| 28 | even asphere | 234.07245 | 19.06661 | air |  |
| 29 | sphere | 1198.42736 | 16.1 | CaF2 |  |
| 30 | sphere | 105.48551 | 314.92653 | air |  |
| 31 | sphere | infinity | -94.11763 | mirror | folding mirror |
| 32 | sphere | -386.1051 | -31.07059 | CaF2 |  |
| 33 | even asphere | 670.19014 | -2.22761 | air |  |
| 34 | sphere | -801.74027 | -25.67667 | CaF2 |  |
| 35 | sphere | 587.85913 | -25.25053 | air |  |
| 36 | sphere | -546.02372 | -15.716 | CaF2 |  |
| 37 | sphere | -1295.69292 | -105.84831 | air |  |
| 38 | sphere | -190.67982 | -20.25144 | CaF2 |  |
| 39 | sphere | -330.13357 | -54.90451 | air |  |
| 40 | sphere | 184.97462 | -12 | CaF2 |  |
| 41 | even asphere | -9146.49492 | -41.88823 | air |  |
| 42 | sphere | -1110.0551 | -12 | CaF2 |  |
| 43 | sphere | -348.04948 | -79.12213 | air |  |
| 44 | sphere | -239.27227 | -12 | CaF2 |  |
| 45 | even asphere | -239.7777 | -19.71901 | air |  |
| 46 | sphere | -506.87202 | -18.69178 | CaF2 |  |
| 47 | sphere | -3473.9632 | -1.00717 | air |  |
| 48 | even asphere | -314.81982 | -37.08372 | CaF2 |  |
| 49 | sphere | 1217.70424 | -19.80658 | air |  |
| 50 | sphere | 296.43508 | -19.31141 | CaF2 |  |
| 51 | sphere | 602.79243 | -2.45925 | air |  |
| 52 | sphere | infinity | -1.1932 | air | aperture stop |
| 53 | sphere | -991.13744 | -29.08931 | CaF2 |  |
| 54 | even asphere | 373.20653 | -50.9293 | air |  |
| 55 | sphere | -184.84388 | -33.97952 | CaF2 |  |
| 56 | sphere | -324.69272 | -1.10056 | air |  |
| 57 | even asphere | -155.6589 | -43.64555 | CaF2 |  |
| 58 | sphere | 2956.61316 | -1.03736 | air |  |
| 59 | sphere | -148.36253 | -34.13436 | CaF2 |  |
| 60 | even asphere | -1019.14352 | -9.67762 | air |  |
| 61 | sphere | -11758.61646 | -15.04935 | CaF2 |  |
| 62 | sphere | -700.59292 | -1.06311 | air |  |
| 63 | sphere | -188.8697 | -37.96727 | CaF2 |  |
| 64 | sphere | -3150.51588 | -9.46301 | air |  |
| 65 | sphere | infinity |  |  | image |

Materials: the indices are CaF2 1.56 at 157.6 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0.8231925 | 1.757709E-08 | 8.649041E-13 | 9.837938E-18 | -6.927911E-22 | 1.885759E-25 | -1.443122E-29 | 4.818413E-34 |
| 11 | 0.2012405 | 1.07576E-07 | 7.873867E-11 | 2.265504E-14 | -2.464768E-17 | 6.896271E-21 | -1.486043E-25 | -5.402033E-28 |
| 19 | 0.6087856 | -2.115076E-08 | -4.113005E-13 | -1.276655E-17 | 8.391148E-22 | -1.705301E-25 | 1.321175E-29 | -4.551009E-34 |
| 24 | -0.3500545 | -4.437823E-08 | -5.487449E-13 | 6.043631E-17 | 6.548473E-22 | -3.042504E-25 | 2.701935E-29 | -8.667684E-34 |
| 28 | -0.3500545 | -4.437823E-08 | -5.487449E-13 | 6.043631E-17 | 6.548473E-22 | -3.042504E-25 | 2.701935E-29 | -8.667684E-34 |
| 33 | -0.7385015 | -4.492625E-09 | -8.936495E-14 | 7.619513E-19 | -1.136942E-22 | 1.57185E-26 | -8.534403E-31 | 1.90424E-35 |
| 41 | -5930.601 | -3.719249E-08 | 3.119095E-12 | 7.589967E-18 | -1.266827E-21 | -2.603875E-26 | 1.073921E-29 | -3.934649E-34 |
| 45 | 0.3803091 | -6.096883E-09 | -1.553592E-12 | 7.459325E-17 | 1.372935E-21 | -2.458714E-25 | 1.431932E-29 | -5.167212E-34 |
| 48 | 0.8640243 | -4.057559E-09 | -1.123729E-12 | 1.215477E-17 | 5.302362E-21 | -3.195123E-25 | 1.301877E-29 | -1.163602E-34 |
| 54 | -1.469354 | -2.795557E-08 | -2.120861E-13 | 1.664543E-17 | 9.705743E-22 | -8.673097E-26 | 1.169492E-29 | -4.509501E-34 |
| 57 | -0.3427727 | 1.571817E-08 | 1.722881E-12 | -9.326799E-18 | 5.155239E-21 | -3.369738E-25 | 1.372621E-29 | -6.069227E-34 |
| 60 | 1.957877 | -1.708824E-08 | -1.210579E-12 | 3.986155E-16 | -5.246616E-20 | 2.480073E-24 | -1.103509E-29 | -8.140743E-33 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.25 |  | 0.001 | printed | table 9 in text.md |
| bf | paraxial image from the last surface of the table |  | -9.46301 | mm | 0.004 | printed | table 10 in text.md |

## Printed but not compared

- Distance from object to image in the folded machine L = 1567.89 mm, and the powers and ratios
  above the table.
- The curves of the lateral aberrations.

## Notes

- The path difference on the axis stays below a tenth of a wave at the full aperture. One wrong
  digit would give hundreds of waves, so the whole table is right.
- The two folding mirrors (FM1 and FM2) stand at 45 degrees in the machine. As in the patent, they
  are flat mirrors on one straight axis here.
- Surfaces next to the concave mirror appear twice, because the light passes these lenses on the way
  there and back.
- The printed field at the wafer lies between 3.13 and 16.5 mm from the axis, a rectangle of at
  least 26 x 7 mm.
- US7053986B2 has the same table.
- The patent prints the numerical aperture at the wafer, 0.86. At the reticle it is 4 times smaller.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Aperture: the patent gives the numerical aperture at the image, 0.86. At the object it is
  smaller by the magnification.
