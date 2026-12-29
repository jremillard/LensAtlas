# Catadioptric lithography lens 1:4 NA 1.3, water immersion, 193 nm

- lens: US6995833B2/embodiment-7
- source: US6995833B2
- example: embodiment 7, tables 13 and 14 in text.md
- type: lithography, mirrors and lenses
- elements: 30
- surfaces: sphere, even asphere, mirror
- materials: fused silica and calcium fluoride, water
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 1.3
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
- Refractive index is at 193.0 nm, as printed: SiO2 1.5609, CaF2 1.5018, water 1.437.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 45.17502 from surface 1.
- Stop: surface 54.
- Numerical aperture at the object 0.325.
- Field: image heights up to 14.
- Image: surface 63, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -163.55145 | 40.20723 | SiO2 |  |
| 2 | sphere | -359.84795 | 1 | air |  |
| 3 | sphere | 626.20592 | 22.39508 | SiO2 |  |
| 4 | even asphere | -405 | 1 | air |  |
| 5 | sphere | 399.06366 | 28.8588 | CaF2 |  |
| 6 | sphere | -653.82642 | 1 | air |  |
| 7 | sphere | 241.35887 | 37.1157 | SiO2 |  |
| 8 | sphere | -951.60096 | 42.4289 | air |  |
| 9 | sphere | 120.13808 | 50 | SiO2 |  |
| 10 | sphere | 949.99519 | 21.58565 | air |  |
| 11 | sphere | -720.92407 | 50 | SiO2 |  |
| 12 | sphere | 1601.86158 | 69.82644 | air |  |
| 13 | sphere | -81.61049 | 50 | SiO2 |  |
| 14 | sphere | -105 | 80.96225 | air |  |
| 15 | sphere | -333.25886 | 50 | SiO2 |  |
| 16 | sphere | -198.02368 | 1 | air |  |
| 17 | sphere | -3973.53837 | 44.82861 | CaF2 |  |
| 18 | sphere | -304.90999 | 1 | air |  |
| 19 | even asphere | 275.32316 | 50.87725 | CaF2 |  |
| 20 | sphere | -1869.89917 | 526.38065 | air |  |
| 21 | sphere | -216.40277 | 16.3445 | SiO2 |  |
| 22 | sphere | 647.47738 | 45.17972 | air |  |
| 23 | even asphere | -144.10382 | 17.977 | SiO2 |  |
| 24 | sphere | -464.80018 | 39.11417 | air |  |
| 25 | sphere | -196.61753 | -39.11417 | mirror | concave mirror |
| 26 | sphere | -464.80018 | -17.977 | SiO2 |  |
| 27 | even asphere | -144.10382 | -45.17972 | air |  |
| 28 | sphere | 647.47738 | -16.3445 | SiO2 |  |
| 29 | sphere | -216.40277 | -445.88654 | air |  |
| 30 | sphere | infinity | 229.9065 | mirror | folding mirror |
| 31 | sphere | -1262.48951 | 22.8387 | SiO2 |  |
| 32 | sphere | -540.95423 | 1 | air |  |
| 33 | sphere | 5306.05887 | 25.93914 | SiO2 |  |
| 34 | sphere | -966.16176 | 1 | air |  |
| 35 | sphere | 785.96285 | 31.80902 | SiO2 |  |
| 36 | sphere | -3720.18615 | 386.30091 | air |  |
| 37 | sphere | infinity | -163.96908 | mirror | folding mirror |
| 38 | sphere | -211.23856 | -43.25638 | SiO2 |  |
| 39 | sphere | -434.04046 | -113.09484 | air |  |
| 40 | sphere | -6008.82934 | -18 | SiO2 |  |
| 41 | sphere | -155.41531 | -74.07301 | air |  |
| 42 | sphere | 645.49454 | -18 | SiO2 |  |
| 43 | even asphere | -734.5203 | -55.67757 | air |  |
| 44 | sphere | -290.87337 | -15.37576 | SiO2 |  |
| 45 | sphere | -337.78602 | -30.06546 | air |  |
| 46 | sphere | -346.14457 | -44.99901 | SiO2 |  |
| 47 | sphere | -2057.5028 | -1 | air |  |
| 48 | even asphere | -301.88346 | -65.97155 | SiO2 |  |
| 49 | sphere | 940.17883 | -40.10072 | air |  |
| 50 | sphere | 305.94369 | -23.78347 | SiO2 |  |
| 51 | sphere | 3176.73354 | -1 | air |  |
| 52 | even asphere | -367.85832 | -50.82828 | SiO2 |  |
| 53 | sphere | 1232.69785 | -1 | air |  |
| 54 | sphere | infinity | -1.0081 | air | aperture stop |
| 55 | sphere | -376.13288 | -64.87849 | SiO2 |  |
| 56 | sphere | 1468.96802 | -1 | air |  |
| 57 | even asphere | -199.03661 | -65.00145 | SiO2 |  |
| 58 | sphere | 12769.9373 | -1 | air |  |
| 59 | sphere | -91.80284 | -45.69624 | SiO2 |  |
| 60 | even asphere | -180.85062 | -1 | air |  |
| 61 | sphere | -88.05912 | -48.98059 | CaF2 |  |
| 62 | sphere | infinity | -0.48376 | water |  |
| 63 | sphere | infinity |  |  | image |

Materials: the indices are SiO2 1.5609, CaF2 1.5018, water 1.437 at 193.0 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -0.8457059 | 3.730962E-08 | 6.94104E-13 | 4.119594E-18 | 3.880816E-22 | -1.180363E-25 | 8.990058E-30 | -2.630036E-34 |
| 19 | 0.8631092 | -1.076495E-08 | -1.450559E-13 | -2.255607E-18 | -2.209803E-23 | -2.067162E-27 | 5.778163E-32 | -1.858768E-36 |
| 23 | -0.2099377 | 1.960978E-08 | 1.240831E-12 | 5.572912E-17 | 1.981631E-21 | 7.947697E-26 | 2.209766E-30 | 7.635654E-35 |
| 27 | -0.2099377 | 1.960978E-08 | 1.240831E-12 | 5.572912E-17 | 1.981631E-21 | 7.947697E-26 | 2.209766E-30 | 7.635654E-35 |
| 43 | 19.33946 | -1.18625E-08 | -2.597548E-13 | -1.393731E-17 | -8.816454E-23 | -6.459428E-26 | 3.206873E-30 | -2.320899E-34 |
| 48 | -0.7834348 | 5.135736E-09 | 1.305507E-13 | -9.684862E-19 | 7.766507E-23 | -1.209707E-27 | 2.935626E-32 | -1.92535E-37 |
| 52 | -0.06051382 | 2.15503E-08 | -7.945184E-14 | 2.282806E-18 | -2.592429E-22 | 7.085388E-27 | -8.300162E-32 | 3.730985E-37 |
| 57 | -0.2118548 | 9.876014E-09 | 2.499851E-15 | -7.65128E-18 | 3.142967E-22 | 3.052543E-26 | -1.178103E-30 | 1.295929E-35 |
| 60 | 0.9389581 | -3.706946E-08 | -5.025562E-12 | 6.705793E-16 | -8.669953E-20 | 1.437866E-23 | -1.256408E-27 | 5.393982E-32 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.25 |  | 0.001 | printed | table 13 in text.md |
| bf | paraxial image from the last surface of the table |  | -0.48376 | mm | 0.004 | printed | table 14 in text.md |

## Printed but not compared

- Distance from object to image in the folded machine L = 1759 mm, and the powers and ratios above
  the table.
- The curves of the lateral aberrations.

## Notes

- The path difference on the axis stays below a tenth of a wave at the full aperture. One wrong
  digit would give hundreds of waves, so the whole table is right.
- The two folding mirrors (FM1 and FM2) stand at 45 degrees in the machine. As in the patent, they
  are flat mirrors on one straight axis here.
- Surfaces next to the concave mirror appear twice, because the light passes these lenses on the way
  there and back.
- The printed field at the wafer lies between 3 and 14 mm from the axis, a rectangle of at least 17
  x 8.1 mm.
- US7053986B2 has the same tables, but its text lost half of the aspheric terms.
- The patent prints the numerical aperture at the wafer, 1.3. At the reticle it is 4 times smaller.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Aperture: the patent gives the numerical aperture at the image, 1.3. At the object it is
  smaller by the magnification.
