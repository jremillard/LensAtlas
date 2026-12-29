# Lithography lens for 193 nm, 1:4, NA 0.75, with six aspheres

- lens: US6606144B1/embodiment-5
- source: US6606144B1
- example: Fifth Embodiment, table 6 in text.md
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

- Object at a distance of 55.000003 from surface 1.
- Stop: surface 27.
- Numerical aperture at the object 0.1875.
- Field: image heights up to 13.75.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 15 | SiO2 |  |
| 2 | 314.62704 | 27.244624 | air | asphere |
| 3 | -123.18686 | 27.378474 | SiO2 |  |
| 4 | -266.68374 | 14.602794 | air |  |
| 5 | -150 | 50 | SiO2 | asphere |
| 6 | -244.34192 | 1 | air |  |
| 7 | -1198.84474 | 44.914055 | SiO2 |  |
| 8 | -232.66356 | 1 | air |  |
| 9 | 5275.64252 | 43.090859 | SiO2 |  |
| 10 | -360.63034 | 5.030036 | air |  |
| 11 | 285.72583 | 47.577067 | SiO2 |  |
| 12 | 4561.05389 | 6.030041 | air |  |
| 13 | 212.35017 | 50 | SiO2 |  |
| 14 | 796.03296 | 35.691263 | air |  |
| 15 | 762.23216 | 50 | SiO2 |  |
| 16 | 147.63565 | 50.187741 | air | asphere |
| 17 | -185.70008 | 15 | SiO2 |  |
| 18 | 639.43295 | 15.70172 | air |  |
| 19 | -153.51758 | 15 | SiO2 |  |
| 20 | 185.58159 | 20.611177 | air | asphere |
| 21 | -255.87716 | 50 | CaF2 |  |
| 22 | -249.68527 | 3.980529 | air |  |
| 23 | -3778.76287 | 35 | CaF2 |  |
| 24 | -224.75345 | 129.599557 | air |  |
| 25 | 280 | 50 | SiO2 |  |
| 26 | -913.12886 | 10.916703 | air |  |
| 27 | infinity | 33.865871 | air | stop |
| 28 | -361.62622 | 24.106015 | SiO2 |  |
| 29 | 416.11728 | 5.557131 | air | asphere |
| 30 | 416.69495 | 44.381334 | SiO2 |  |
| 31 | -543.90687 | 1 | air |  |
| 32 | 590.20673 | 38.166548 | SiO2 |  |
| 33 | -590.20673 | 24.232291 | air |  |
| 34 | 180 | 39.24385 | SiO2 |  |
| 35 | 309.3834 | 8.819688 | air |  |
| 36 | 150 | 50 | SiO2 |  |
| 37 | 225.00345 | 1.166306 | air | asphere |
| 38 | 114.38119 | 43.612328 | CaF2 |  |
| 39 | 390.97069 | 5.290357 | air |  |
| 40 | -7097.2808 | 50 | CaF2 |  |
| 41 | infinity | 10.999994 | air |  |

CaF2 is calcium fluoride with the index 1.501455; SiO2 is fused silica with the index 1.560326.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -9.69228E-08 | 3.26972E-12 | -9.44059E-17 | 4.73154E-21 | 7.28259E-25 | -5.82964E-30 |
| 5 | 0 | -2.43951E-08 | -1.20134E-12 | -6.59871E-17 | -3.99458E-21 | -8.78285E-26 | -2.31429E-29 |
| 16 | 0 | 2.933E-09 | 1.97746E-12 | 8.8571E-17 | 3.356E-21 | 7.61535E-25 | 3.65525E-29 |
| 20 | 0 | 5.0609E-08 | -9.2644E-12 | 2.9234E-16 | 2.02698E-20 | -2.64577E-24 | 1.25177E-28 |
| 29 | 0 | 1.4237E-08 | 5.64687E-14 | -2.38454E-18 | -2.31787E-23 | 2.48738E-28 | -3.96109E-33 |
| 37 | 0 | 3.28323E-09 | -1.04463E-12 | -3.54474E-17 | -1.25502E-21 | -3.70501E-28 | 1.57184E-30 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, with sign |  | -0.25 |  | 0.001 | printed | text in front of table 4 |
| image | paraxial image behind the last surface |  | 10.999994 | mm | 0.05 | printed | WD, head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: a quarter of the printed 0.75 at the wafer.
- Field: half of the printed diameter of the image circle.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of less than 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
