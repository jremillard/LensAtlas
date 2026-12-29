# Catadioptric lithography lens 1:4 NA 0.85, 157 nm

- lens: US6995833B2/embodiment-4
- source: US6995833B2
- example: embodiment 4, tables 7 and 8 in text.md
- type: lithography, mirrors and lenses
- elements: 33
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.85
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

- Object at a distance of 59.03313 from surface 1.
- Stop: surface 56.
- Numerical aperture at the object 0.2125.
- Field: image heights up to 15.5.
- Image: surface 73, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -128.54939 | 15 | CaF2 |  |
| 2 | sphere | -169.06697 | 1 | air |  |
| 3 | sphere | 749.95392 | 22.24024 | CaF2 |  |
| 4 | even asphere | -344.1529 | 1 | air |  |
| 5 | sphere | 334.23821 | 27.32038 | CaF2 |  |
| 6 | sphere | -601.29488 | 49.51914 | air |  |
| 7 | sphere | -1054.993 | 20.67156 | CaF2 |  |
| 8 | sphere | -234.59444 | 1 | air |  |
| 9 | sphere | 90.109 | 30.76322 | CaF2 |  |
| 10 | sphere | 212.96965 | 82.57235 | air |  |
| 11 | even asphere | -117.54375 | 28.36649 | CaF2 |  |
| 12 | sphere | -459.69176 | 73.79791 | air |  |
| 13 | sphere | -182.53397 | 28.89626 | CaF2 |  |
| 14 | sphere | -125 | 1 | air |  |
| 15 | sphere | -467.63 | 29.86618 | CaF2 |  |
| 16 | sphere | -200 | 1 | air |  |
| 17 | sphere | -857.36732 | 35.07798 | CaF2 |  |
| 18 | sphere | -220.56363 | 34.91719 | air |  |
| 19 | even asphere | 284.84572 | 36.80779 | CaF2 |  |
| 20 | sphere | -1000 | 110.77546 | air |  |
| 21 | sphere | infinity | -276.97393 | mirror | folding mirror |
| 22 | sphere | 802.30769 | -30 | CaF2 |  |
| 23 | sphere | 240 | -4.81827 | air |  |
| 24 | sphere | 201.39006 | -15 | CaF2 |  |
| 25 | sphere | 1438.43491 | -68.997 | air |  |
| 26 | sphere | 104.03778 | -16.1 | CaF2 |  |
| 27 | sphere | 710.52471 | -21 | air |  |
| 28 | even asphere | 224.49186 | -17.5 | CaF2 |  |
| 29 | sphere | 415.30228 | -38 | air |  |
| 30 | sphere | 190.01543 | 38 | mirror | concave mirror |
| 31 | sphere | 415.30228 | 17.5 | CaF2 |  |
| 32 | even asphere | 224.49186 | 21 | air |  |
| 33 | sphere | 710.52471 | 16.1 | CaF2 |  |
| 34 | sphere | 104.03778 | 68.997 | air |  |
| 35 | sphere | 1438.43491 | 15 | CaF2 |  |
| 36 | sphere | 201.39006 | 4.81827 | air |  |
| 37 | sphere | 240 | 30 | CaF2 |  |
| 38 | sphere | 802.30769 | 276.97393 | air |  |
| 39 | sphere | infinity | -121.5616 | mirror | folding mirror |
| 40 | sphere | -963.12119 | -32.57281 | CaF2 |  |
| 41 | even asphere | 461.1772 | -1 | air |  |
| 42 | sphere | -599.6024 | -30.17525 | CaF2 |  |
| 43 | sphere | 978.00768 | -25.49156 | air |  |
| 44 | sphere | -304.43231 | -26.15498 | CaF2 |  |
| 45 | sphere | -926.49316 | -128.86452 | air |  |
| 46 | sphere | -154.29841 | -17.80445 | CaF2 |  |
| 47 | sphere | -213.33844 | -40.26858 | air |  |
| 48 | even asphere | 324.14407 | -15 | CaF2 |  |
| 49 | sphere | -133.02338 | -161.2319 | air |  |
| 50 | sphere | -236.83161 | -12 | CaF2 |  |
| 51 | even asphere | -230.14771 | -11.60621 | air |  |
| 52 | sphere | -366.92825 | -20.06836 | CaF2 |  |
| 53 | sphere | -29080.77499 | -1 | air |  |
| 54 | even asphere | -431.76224 | -23.7108 | CaF2 |  |
| 55 | sphere | 889.47737 | -1 | air |  |
| 56 | sphere | infinity | -16.13423 | air | aperture stop |
| 57 | sphere | 315 | -20 | CaF2 |  |
| 58 | sphere | 607.62068 | -1 | air |  |
| 59 | sphere | -579.20772 | -24.01953 | CaF2 |  |
| 60 | even asphere | 555.02345 | -1 | air |  |
| 61 | sphere | -220 | -30 | CaF2 |  |
| 62 | sphere | -540.25514 | -1 | air |  |
| 63 | sphere | -206.38722 | -21.56461 | CaF2 |  |
| 64 | sphere | -419.52531 | -1 | air |  |
| 65 | even asphere | -196.08302 | -33.07321 | CaF2 |  |
| 66 | sphere | -1478.06687 | -1 | air |  |
| 67 | sphere | -195.58613 | -31.1923 | CaF2 |  |
| 68 | even asphere | -1348.2467 | -1 | air |  |
| 69 | sphere | -145.60589 | -24.66667 | CaF2 |  |
| 70 | sphere | -389.06764 | -6.45937 | air |  |
| 71 | sphere | -303.06065 | -33.60956 | CaF2 |  |
| 72 | sphere | infinity | -3.27422 | air |  |
| 73 | sphere | infinity |  |  | image |

Materials: the indices are CaF2 1.56 at 157.6 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -1.576022 | 2.7496E-08 | 9.729677E-13 | -1.27713E-17 | 2.225816E-20 | -4.105454E-24 | 3.799466E-28 | -1.39484E-32 |
| 11 | 0.5398859 | 9.941599E-08 | 1.008852E-10 | 2.161466E-14 | -3.180325E-17 | 2.422684E-20 | -1.200636E-23 | 2.438787E-27 |
| 19 | 0.9881587 | -1.190329E-08 | -1.467604E-13 | -2.021605E-18 | -2.15676E-23 | -5.908111E-27 | 4.562459E-31 | -1.360043E-35 |
| 28 | 0.6909633 | -3.671657E-08 | -6.467565E-13 | 1.459521E-17 | 8.619144E-23 | -2.188575E-25 | 2.816037E-29 | -1.32253E-33 |
| 32 | 0.6909633 | -3.671657E-08 | -6.467565E-13 | 1.459521E-17 | 8.619144E-23 | -2.188575E-25 | 2.816037E-29 | -1.32253E-33 |
| 41 | 1.388425 | -2.495505E-09 | -3.321853E-14 | -9.875212E-19 | 1.246002E-22 | -8.413556E-27 | 2.641064E-31 | -2.958734E-36 |
| 48 | -2.491892 | 2.887198E-08 | -3.549585E-12 | 2.157528E-16 | -1.726602E-20 | 3.417355E-24 | -4.843851E-28 | 2.840659E-32 |
| 51 | 0.9988626 | -1.723317E-08 | -6.992055E-13 | 1.517125E-16 | -2.338026E-21 | 4.221164E-25 | -3.974401E-29 | 6.943535E-34 |
| 54 | 2.150204 | -7.492977E-09 | -9.305985E-13 | 1.250777E-16 | 4.967014E-21 | -6.965123E-27 | 1.035065E-29 | 1.775542E-34 |
| 60 | -1.936949 | -2.876345E-08 | 3.397155E-13 | 3.213102E-17 | 1.998807E-21 | 6.170818E-26 | 5.819869E-30 | -1.179761E-33 |
| 65 | -0.6482719 | 2.049179E-08 | 1.941702E-12 | -1.671915E-16 | 6.533044E-21 | 1.905257E-25 | -5.916422E-29 | -1.95491E-34 |
| 68 | 144.8941 | -1.848238E-08 | -2.340555E-12 | -2.577542E-16 | 1.209846E-19 | -3.142789E-23 | 3.718178E-27 | -2.555341E-31 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.25 |  | 0.001 | printed | table 7 in text.md |
| bf | paraxial image from the last surface of the table |  | -3.27422 | mm | 0.004 | printed | table 8 in text.md |

## Printed but not compared

- Distance from object to image in the folded machine L = 1610.13 mm, and the powers and ratios
  above the table.
- The curves of the lateral aberrations.

## Notes

- The path difference on the axis stays below a tenth of a wave at the full aperture. One wrong
  digit would give hundreds of waves, so the whole table is right.
- The two folding mirrors (FM1 and FM2) stand at 45 degrees in the machine. As in the patent, they
  are flat mirrors on one straight axis here.
- Surfaces next to the concave mirror appear twice, because the light passes these lenses on the way
  there and back.
- The printed field at the wafer lies between 2.25 and 15.5 mm from the axis, a rectangle of at
  least 26 x 7 mm.
- US7053986B2 has the same table.
- The patent prints the numerical aperture at the wafer, 0.85. At the reticle it is 4 times smaller.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Aperture: the patent gives the numerical aperture at the image, 0.85. At the object it is
  smaller by the magnification.
