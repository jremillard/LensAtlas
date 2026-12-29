# Catadioptric lithography lens 1:8 NA 1.35, water immersion, 193 nm

- lens: US6995833B2/embodiment-9
- source: US6995833B2
- example: embodiment 9, tables 17 and 18 in text.md
- type: lithography, mirrors and lenses
- elements: 29
- surfaces: sphere, even asphere, mirror
- materials: fused silica and calcium fluoride, water
- configurations: 1
- object: finite
- magnification: -0.125
- numerical_aperture: 1.35
- wavelength_um: 0.193
- reading: AI

## Description

A lens for a chip-making machine (stepper) that prints the pattern of a mask on a silicon wafer, 8
times smaller, by Canon. Lenses make a first intermediate image, a concave mirror with a few lenses
in front of it a second one, and a last lens group the final image. Two flat mirrors fold the light.
The field lies beside the axis. Water fills the gap between the last lens and the wafer.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 193.0 nm, as printed: SiO2 1.5609, CaF2 1.5018, water 1.437.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 130.20833 from surface 1.
- Stop: surface 52.
- Numerical aperture at the object 0.16875.
- Field: image heights up to 10.3.
- Image: surface 61, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -486.5653 | 15.00096 | SiO2 |  |
| 2 | sphere | -3101.02582 | 1 | air |  |
| 3 | sphere | 231.06784 | 31.83036 | SiO2 |  |
| 4 | even asphere | -332567.28878 | 1 | air |  |
| 5 | sphere | 323.02816 | 33.68869 | SiO2 |  |
| 6 | sphere | -1543.68665 | 44.93138 | air |  |
| 7 | sphere | 189.51087 | 32.72995 | SiO2 |  |
| 8 | sphere | 1392.22713 | 1 | air |  |
| 9 | sphere | 379.15724 | 16.05595 | SiO2 |  |
| 10 | sphere | 1209.58329 | 118.79104 | air |  |
| 11 | sphere | 907.52582 | 15 | SiO2 |  |
| 12 | sphere | 573.25035 | 32.44034 | air |  |
| 13 | sphere | -65.26274 | 54.35428 | SiO2 |  |
| 14 | sphere | -99.06292 | 1 | air |  |
| 15 | sphere | -311.87561 | 37.5572 | SiO2 |  |
| 16 | sphere | -135.08941 | 1.00495 | air |  |
| 17 | sphere | 542.10439 | 34.59664 | SiO2 |  |
| 18 | sphere | -388.89034 | 9.5063 | air |  |
| 19 | even asphere | 251.45912 | 33.91586 | SiO2 |  |
| 20 | sphere | -2718.98055 | 400.8964 | air |  |
| 21 | sphere | -169.28348 | 21.21541 | SiO2 |  |
| 22 | sphere | -3584.89452 | 29.47604 | air |  |
| 23 | even asphere | -142.91647 | 21.65833 | SiO2 |  |
| 24 | sphere | -550.12289 | 29.06864 | air |  |
| 25 | sphere | -176.45169 | -29.06864 | mirror | concave mirror |
| 26 | sphere | -550.12289 | -21.65833 | SiO2 |  |
| 27 | even asphere | -142.91647 | -29.47604 | air |  |
| 28 | sphere | -3584.89452 | -21.21541 | SiO2 |  |
| 29 | sphere | -169.28348 | -288.91741 | air |  |
| 30 | sphere | infinity | 173.92119 | mirror | folding mirror |
| 31 | sphere | -1415.66719 | 17.77721 | SiO2 |  |
| 32 | sphere | -434.1096 | 1.06896 | air |  |
| 33 | sphere | -12196.01923 | 27.71709 | SiO2 |  |
| 34 | sphere | -465.14226 | 5.06132 | air |  |
| 35 | sphere | 747.67938 | 37.10629 | SiO2 |  |
| 36 | sphere | 5377.28976 | 252.60352 | air |  |
| 37 | sphere | infinity | -124.83676 | mirror | folding mirror |
| 38 | sphere | -192.86959 | -33.38633 | SiO2 |  |
| 39 | sphere | -325.47941 | -172.44662 | air |  |
| 40 | sphere | 267.942 | -21.92463 | SiO2 |  |
| 41 | even asphere | -220.09999 | -119.52488 | air |  |
| 42 | sphere | -284.81937 | -21.45152 | SiO2 |  |
| 43 | sphere | -364.34587 | -37.98167 | air |  |
| 44 | sphere | -320.05394 | -44.49918 | SiO2 |  |
| 45 | sphere | -878.10201 | -1 | air |  |
| 46 | even asphere | -262.55054 | -63.65972 | SiO2 |  |
| 47 | sphere | 26148.4328 | -62.35996 | air |  |
| 48 | sphere | 284.13774 | -22.59832 | SiO2 |  |
| 49 | sphere | 838.8265 | -1 | air |  |
| 50 | even asphere | -283.84333 | -45.24747 | SiO2 |  |
| 51 | sphere | -15023796.6998 | -3.00111 | air |  |
| 52 | sphere | infinity | -1 | air | aperture stop |
| 53 | sphere | -276.07517 | -67.68713 | SiO2 |  |
| 54 | sphere | -4860.73737 | -1 | air |  |
| 55 | even asphere | -180.69277 | -61.07528 | SiO2 |  |
| 56 | sphere | -1039.35461 | -1 | air |  |
| 57 | sphere | -92.40826 | -44.33383 | SiO2 |  |
| 58 | even asphere | -178.99277 | -1 | air |  |
| 59 | sphere | -67.9329 | -43.12765 | CaF2 |  |
| 60 | sphere | infinity | -0.46939 | water |  |
| 61 | sphere | infinity |  |  | image |

Materials: the indices are SiO2 1.5609, CaF2 1.5018, water 1.437 at 193.0 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -21479000 | 3.74933E-08 | 1.970547E-13 | -2.130192E-19 | 8.247744E-23 | -8.260915E-27 | 4.824234E-31 | -8.680517E-36 |
| 19 | 1.778306 | -2.384853E-08 | -5.523103E-13 | -1.265419E-17 | -8.833538E-22 | 5.242704E-26 | -5.020206E-30 | 9.805998E-35 |
| 23 | -0.07011156 | 3.208451E-08 | 1.390429E-12 | 7.954938E-17 | 8.854393E-22 | 7.262098E-25 | -1.812557E-28 | 1.120765E-32 |
| 27 | -0.07011156 | 3.208451E-08 | 1.390429E-12 | 7.954938E-17 | 8.854393E-22 | 7.262098E-25 | -1.812557E-28 | 1.120765E-32 |
| 41 | 0.4504983 | -1.169682E-08 | 1.259138E-13 | -9.817312E-18 | -2.250554E-22 | 8.556556E-26 | -1.082856E-29 | 4.475034E-34 |
| 46 | -0.6849227 | 4.022367E-09 | 8.088426E-14 | -5.19835E-19 | 3.36824E-23 | -1.600869E-28 | 5.355569E-33 | 1.335343E-38 |
| 50 | -0.7958376 | 2.601538E-08 | -1.250656E-14 | -1.750622E-18 | -3.218019E-22 | 1.14474E-26 | -1.528227E-31 | 7.67295E-37 |
| 55 | -0.1882451 | 8.953186E-09 | -4.314651E-13 | 6.563698E-19 | 1.296406E-21 | -5.35107E-26 | 1.89133E-30 | -2.153992E-35 |
| 58 | 0.9996148 | -1.704842E-08 | -1.032246E-11 | 1.856197E-15 | -2.89396E-19 | 3.321301E-23 | -2.068161E-27 | 5.463746E-32 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.125 |  | 0.0005 | printed | table 17 in text.md |
| bf | paraxial image from the last surface of the table |  | -0.46939 | mm | 0.004 | printed | table 18 in text.md |

## Printed but not compared

- Distance from object to image in the folded machine L = 1753.20 mm, and the powers and ratios
  above the table.
- The curves of the lateral aberrations.

## Notes

- The path difference on the axis stays below a tenth of a wave at the full aperture. One wrong
  digit would give hundreds of waves, so the whole table is right.
- The two folding mirrors (FM1 and FM2) stand at 45 degrees in the machine. As in the patent, they
  are flat mirrors on one straight axis here.
- Surfaces next to the concave mirror appear twice, because the light passes these lenses on the way
  there and back.
- The printed field at the wafer lies between 2.06 and 10.3 mm from the axis, a rectangle of at
  least 13 x 5.9 mm.
- US7053986B2 has the same tables, but its text lost half of the aspheric terms.
- The patent prints the numerical aperture at the wafer, 1.35. At the reticle it is 8 times smaller.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Aperture: the patent gives the numerical aperture at the image, 1.35. At the object it is
  smaller by the magnification.
