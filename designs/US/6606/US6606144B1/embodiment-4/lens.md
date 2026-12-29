# Lithography lens for 193 nm, 1:4, NA 0.75, with six aspheres

- lens: US6606144B1/embodiment-4
- source: US6606144B1
- example: Fourth Embodiment, table 5 in text.md
- type: lithography, lenses
- elements: 20
- surfaces: sphere, even asphere
- materials: calcium fluoride and fused silica, one index each
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.75
- wavelength_um: 0.193306
- reading: AI

## Description

A lens for step-and-scan machines with an argon fluoride laser of 193 nm, by Nikon. It makes the
picture of the mask four times smaller on the wafer. The lenses are of fused silica and a few of
calcium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive indices are at the wavelength of the laser, 193.3 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 61.517734 from surface 1.
- Stop: surface 27.
- Numerical aperture at the object 0.1875.
- Field: image heights up to 13.75.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 850.22148 | 15.762264 | SiO2 | asphere |
| 2 | 258.78675 | 32.754986 | air |  |
| 3 | -120.04708 | 29.316457 | SiO2 |  |
| 4 | -1436.64708 | 14.15483 | air | asphere |
| 5 | -262.93413 | 49.861514 | SiO2 |  |
| 6 | -204.39549 | 1 | air |  |
| 7 | 4807.74825 | 47.706981 | SiO2 |  |
| 8 | -334.63584 | 1 | air |  |
| 9 | 943.0275 | 38.323507 | SiO2 |  |
| 10 | -755.20042 | 52.297712 | air |  |
| 11 | 314.4543 | 52.29537 | SiO2 |  |
| 12 | -1342.07699 | 1 | air |  |
| 13 | 220.89539 | 44.997489 | SiO2 | asphere |
| 14 | 1112.83084 | 35.915976 | air |  |
| 15 | 578.45483 | 47.943238 | SiO2 |  |
| 16 | 137.07988 | 34.945536 | air |  |
| 17 | -290.2403 | 22.82165 | SiO2 |  |
| 18 | 284.15051 | 19.770859 | air |  |
| 19 | -144.74289 | 15 | SiO2 |  |
| 20 | 182.1766 | 18.923653 | air | asphere |
| 21 | -316.81092 | 50 | SiO2 |  |
| 22 | -235.35205 | 1 | air |  |
| 23 | -1288.79277 | 48.502244 | SiO2 |  |
| 24 | -310.15694 | 87.817988 | air |  |
| 25 | 280 | 44.217287 | CaF2 |  |
| 26 | -726.8142 | 1 | air |  |
| 27 | infinity | 34.906154 | air | stop |
| 28 | -321.35755 | 24.106015 | SiO2 |  |
| 29 | 527.1445 | 3.20893 | air | asphere |
| 30 | 526.07539 | 41.883852 | SiO2 |  |
| 31 | -420.10068 | 1 | air |  |
| 32 | 501.17942 | 44.518152 | SiO2 |  |
| 33 | -518.35529 | 23.847453 | air |  |
| 34 | 187.0562 | 37.766684 | SiO2 |  |
| 35 | 401.71759 | 3.209637 | air |  |
| 36 | 150.18738 | 50 | SiO2 |  |
| 37 | 247.90367 | 7.654279 | air |  |
| 38 | 129.8809 | 35.932549 | SiO2 |  |
| 39 | 296.77641 | 6.269996 | air | asphere |
| 40 | -55171.62371 | 50 | CaF2 |  |
| 41 | 8863.22783 | 11.723518 | air |  |

CaF2 is calcium fluoride with the index 1.501455; SiO2 is fused silica with the index 1.560326.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 9.739E-08 | -3.04719E-12 | 1.03626E-16 | 9.33452E-21 | -2.59784E-24 | 2.8186E-28 |
| 4 | 0 | 5.25544E-09 | -4.71274E-13 | 5.46888E-17 | -1.77219E-21 | 2.49175E-27 | 4.42229E-30 |
| 13 | 0 | -3.78457E-09 | -1.41446E-13 | -2.31375E-18 | -7.21926E-23 | -4.0732E-28 | -5.95894E-32 |
| 20 | 0 | 6.07276E-08 | -7.00544E-12 | 7.609E-17 | 2.0118E-20 | -1.60443E-24 | 8.56074E-29 |
| 29 | 0 | 1.57329E-08 | -1.67548E-15 | -3.04998E-18 | -4.99814E-24 | 5.52478E-28 | -6.84401E-33 |
| 39 | 0 | -1.83007E-08 | -3.20743E-12 | 4.74775E-17 | -9.90352E-21 | 2.69071E-24 | -1.70233E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, with sign |  | -0.25 |  | 0.001 | printed | text in front of table 4 |
| image | paraxial image behind the last surface |  | 11.723518 | mm | 0.05 | printed | WD, head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: a quarter of the printed 0.75 at the wafer.
- Field: half of the printed diameter of the image circle.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of less than 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
