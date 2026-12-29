# Catadioptric lithography lens 1:4 NA 1.2, water immersion, 193 nm

- lens: US6995833B2/embodiment-6
- source: US6995833B2
- example: embodiment 6, tables 11 and 12 in text.md
- type: lithography, mirrors and lenses
- elements: 30
- surfaces: sphere, even asphere, mirror
- materials: fused silica, water
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 1.2
- wavelength_um: 0.193
- reading: AI

## Description

A lens for a chip-making machine (stepper) that prints the pattern of a mask on a silicon wafer, 4
times smaller, by Canon. Lenses make a first intermediate image, a concave mirror with a few lenses
in front of it a second one, and a last lens group the final image. Two flat mirrors fold the light.
The field lies beside the axis. Water fills the gap between the last lens and the wafer.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 193.0 nm, as printed: SiO2 1.5609, water 1.437.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 64.34385 from surface 1.
- Stop: surface 54.
- Numerical aperture at the object 0.3.
- Field: image heights up to 17.
- Image: surface 63, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -149.75183 | 26.09099 | SiO2 |  |
| 2 | sphere | -218.44939 | 1 | air |  |
| 3 | sphere | 2396.67702 | 28.97069 | SiO2 |  |
| 4 | even asphere | -396.73989 | 1 | air |  |
| 5 | sphere | 516.09139 | 35.82029 | SiO2 |  |
| 6 | sphere | -430.33907 | 10.84902 | air |  |
| 7 | sphere | 223.12587 | 48.98928 | SiO2 |  |
| 8 | sphere | 1383.40789 | 1 | air |  |
| 9 | sphere | 134.00369 | 35.81423 | SiO2 |  |
| 10 | sphere | 366.50519 | 63.92927 | air |  |
| 11 | sphere | -1122.06589 | 54.62215 | SiO2 |  |
| 12 | sphere | -19313.59036 | 71.93406 | air |  |
| 13 | sphere | -113.02146 | 55.79289 | SiO2 |  |
| 14 | sphere | -120.15251 | 23.90335 | air |  |
| 15 | sphere | -374.64398 | 41.20793 | SiO2 |  |
| 16 | sphere | -201.97208 | 1 | air |  |
| 17 | sphere | -1488.50492 | 43.3695 | SiO2 |  |
| 18 | sphere | -266.74881 | 1 | air |  |
| 19 | even asphere | 232.61873 | 46.79106 | SiO2 |  |
| 20 | sphere | -15265.01733 | 423.31789 | air |  |
| 21 | sphere | -165.60762 | 18 | SiO2 |  |
| 22 | sphere | 2610.25929 | 43 | air |  |
| 23 | even asphere | -141.52101 | 18.44904 | SiO2 |  |
| 24 | sphere | -384.71896 | 39.37247 | air |  |
| 25 | sphere | -193.24884 | -39.37247 | mirror | concave mirror |
| 26 | sphere | -384.71896 | -18.44904 | SiO2 |  |
| 27 | even asphere | -141.52101 | -43 | air |  |
| 28 | sphere | 2610.25929 | -18 | SiO2 |  |
| 29 | sphere | -165.60762 | -306.43207 | air |  |
| 30 | sphere | infinity | 247.45784 | mirror | folding mirror |
| 31 | sphere | -735 | 23.74583 | SiO2 |  |
| 32 | sphere | -380.56645 | 1 | air |  |
| 33 | sphere | -7249.2027 | 26.11788 | SiO2 |  |
| 34 | sphere | -644.9778 | 1 | air |  |
| 35 | sphere | 640.81989 | 32.87887 | SiO2 |  |
| 36 | sphere | -3860.84472 | 291.02056 | air |  |
| 37 | sphere | infinity | -153 | mirror | folding mirror |
| 38 | sphere | -220.86072 | -49.01253 | SiO2 |  |
| 39 | sphere | -690.1677 | -72.88062 | air |  |
| 40 | sphere | -3677.9673 | -18 | SiO2 |  |
| 41 | sphere | -151.94597 | -71.35735 | air |  |
| 42 | sphere | 577.21695 | -18 | SiO2 |  |
| 43 | even asphere | -610.59831 | -15.33267 | air |  |
| 44 | sphere | -252.17496 | -15.89391 | SiO2 |  |
| 45 | sphere | -300.5106 | -38.31824 | air |  |
| 46 | sphere | -292.80069 | -35.43518 | SiO2 |  |
| 47 | sphere | -950.77179 | -1 | air |  |
| 48 | even asphere | -245.97037 | -53.99831 | SiO2 |  |
| 49 | sphere | 2057.28159 | -38.92896 | air |  |
| 50 | sphere | 283.55268 | -25 | SiO2 |  |
| 51 | sphere | -355227.48486 | -1 | air |  |
| 52 | even asphere | -328.66462 | -37.86513 | SiO2 |  |
| 53 | sphere | 2983.9632 | -1.02024 | air |  |
| 54 | sphere | infinity | -10.11169 | air | aperture stop |
| 55 | sphere | -390.72131 | -47.6515 | SiO2 |  |
| 56 | sphere | 1425.98062 | -9.92855 | air |  |
| 57 | even asphere | -193.76429 | -62.50116 | SiO2 |  |
| 58 | sphere | 1899.01565 | -3.72073 | air |  |
| 59 | sphere | -98.0575 | -49.82863 | SiO2 |  |
| 60 | even asphere | -185.70257 | -1 | air |  |
| 61 | sphere | -104.55853 | -55.79289 | SiO2 |  |
| 62 | sphere | infinity | -2.49568 | water |  |
| 63 | sphere | infinity |  |  | image |

Materials: the indices are SiO2 1.5609, water 1.437 at 193.0 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 1.401232 | 1.49147E-08 | 2.579155E-13 | 3.658922E-18 | 1.035637E-22 | -1.45156E-26 | 9.06477E-31 | -2.572115E-35 |
| 19 | 0.5274387 | -1.257756E-08 | -2.155703E-13 | -3.96595E-18 | -5.06193E-23 | -4.372997E-27 | 1.311557E-31 | -5.268035E-36 |
| 23 | -0.1364948 | 1.70104E-08 | 1.028792E-12 | 4.633252E-17 | 1.448171E-21 | 1.178716E-25 | -4.598562E-30 | 4.060472E-34 |
| 27 | -0.1364948 | 1.70104E-08 | 1.028792E-12 | 4.633252E-17 | 1.448171E-21 | 1.178716E-25 | -4.598562E-30 | 4.060472E-34 |
| 43 | 0.09591215 | 1.241258E-10 | -5.097072E-14 | 8.978586E-19 | 6.64364E-23 | 1.503646E-27 | -1.697847E-31 | -5.610523E-36 |
| 48 | -1.006751 | 6.714909E-09 | 6.101093E-14 | 1.03824E-18 | 5.999548E-23 | 1.557171E-28 | -9.523159E-33 | 7.662435E-37 |
| 52 | -0.4188964 | 2.347743E-08 | -8.697596E-14 | 1.622228E-18 | -2.628677E-22 | 8.092818E-27 | -1.071834E-31 | 5.817902E-37 |
| 57 | -0.1722694 | 1.154097E-08 | -6.055947E-14 | -1.460241E-19 | 4.475631E-22 | 1.797305E-26 | -1.010578E-30 | 1.323077E-35 |
| 60 | 1.334718 | -4.883784E-08 | -4.3103E-12 | 6.151464E-16 | -6.867197E-20 | 1.145948E-23 | -7.68895E-28 | 2.337414E-32 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.25 |  | 0.001 | printed | table 11 in text.md |
| bf | paraxial image from the last surface of the table |  | -2.49568 | mm | 0.004 | printed | table 12 in text.md |

## Printed but not compared

- Distance from object to image in the folded machine L = 1663.38 mm, and the powers and ratios
  above the table.
- The curves of the lateral aberrations.

## Notes

- The path difference on the axis stays below a tenth of a wave at the full aperture. One wrong
  digit would give hundreds of waves, so the whole table is right.
- The two folding mirrors (FM1 and FM2) stand at 45 degrees in the machine. As in the patent, they
  are flat mirrors on one straight axis here.
- Surfaces next to the concave mirror appear twice, because the light passes these lenses on the way
  there and back.
- The printed field at the wafer lies between 3.38 and 17 mm from the axis, a rectangle of at least
  26 x 7.5 mm.
- US7053986B2 has the same tables, but its text lost half of the aspheric terms.
- The patent prints the numerical aperture at the wafer, 1.2. At the reticle it is 4 times smaller.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Aperture: the patent gives the numerical aperture at the image, 1.2. At the object it is
  smaller by the magnification.
