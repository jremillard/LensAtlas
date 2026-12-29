# Lithography lens for 193 nm, 1:4, NA 0.75, with six aspheres

- lens: US6606144B1/embodiment-6
- source: US6606144B1
- example: Sixth Embodiment, table 7 in text.md
- type: lithography, lenses
- elements: 28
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

- Object at a distance of 63.74976 from surface 1.
- Stop: surface 39.
- Numerical aperture at the object 0.1875.
- Field: image heights up to 13.75.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -384.26106 | 15 | SiO2 |  |
| 2 | 281.85126 | 11.978853 | air |  |
| 3 | 348.95782 | 28.971808 | SiO2 |  |
| 4 | -344.97594 | 1 | air |  |
| 5 | 838.59364 | 22.091944 | SiO2 |  |
| 6 | -491.36531 | 1 | air |  |
| 7 | 404.67369 | 24.295064 | SiO2 |  |
| 8 | -747.5633 | 1 | air |  |
| 9 | 231.07842 | 15 | SiO2 |  |
| 10 | 134.40371 | 10.555015 | air |  |
| 11 | 220.98194 | 31.018759 | SiO2 |  |
| 12 | -376.01279 | 1 | air |  |
| 13 | -2565.43982 | 31.29661 | SiO2 |  |
| 14 | 150.78493 | 21.342695 | air |  |
| 15 | -265.42164 | 15 | SiO2 |  |
| 16 | 205.74686 | 22.633359 | air |  |
| 17 | -175.10057 | 15 | SiO2 |  |
| 18 | 384.28896 | 26.307128 | air |  |
| 19 | -337.20967 | 15 | SiO2 | asphere |
| 20 | -2665.09055 | 11.89008 | air |  |
| 21 | -355.33094 | 23.660088 | SiO2 |  |
| 22 | -212.64088 | 1 | air |  |
| 23 | 9025.03298 | 37.428886 | SiO2 |  |
| 24 | -307.87323 | 1 | air |  |
| 25 | -3478.34934 | 35.232416 | SiO2 |  |
| 26 | -350 | 1 | air |  |
| 27 | 655.38208 | 45.610359 | SiO2 |  |
| 28 | -513.31974 | 1 | air |  |
| 29 | 213.3262 | 57.138993 | SiO2 |  |
| 30 | -4397.04839 | 33.096623 | air |  |
| 31 | 887.72778 | 15 | SiO2 |  |
| 32 | 161.65056 | 57.435235 | air |  |
| 33 | -157.17781 | 15 | SiO2 | asphere |
| 34 | 219.87361 | 32.15095 | air |  |
| 35 | -255.3912 | 15 | SiO2 |  |
| 36 | -8581.78601 | 11.40507 | air | asphere |
| 37 | -388.87067 | 44.944016 | CaF2 |  |
| 38 | -218.37501 | 1 | air |  |
| 39 | infinity | 14.244161 | air | stop |
| 40 | 2733.8701 | 44.018422 | CaF2 |  |
| 41 | -283.88458 | 1 | air |  |
| 42 | 336.30525 | 43.993297 | CaF2 |  |
| 43 | -1641.02052 | 26.208757 | air |  |
| 44 | -305.07796 | 25 | SiO2 |  |
| 45 | -428.53617 | 9.225281 | air |  |
| 46 | 704.67535 | 38.550758 | SiO2 |  |
| 47 | -708.09492 | 1 | air |  |
| 48 | 210.28367 | 39.284351 | CaF2 |  |
| 49 | 533.77492 | 1 | air |  |
| 50 | 178.5076 | 37.746739 | CaF2 |  |
| 51 | 379.62268 | 1.057673 | air |  |
| 52 | 169.0125 | 33.580626 | CaF2 |  |
| 53 | 510.82832 | 7.325751 | air |  |
| 54 | 4574.64963 | 50 | SiO2 |  |
| 55 | 379.11421 | 2.326181 | air |  |
| 56 | 563.01655 | 50 | SiO2 |  |
| 57 | -4692.22208 | 11.204291 | air |  |

CaF2 is calcium fluoride with the index 1.501455; SiO2 is fused silica with the index 1.560326.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 19 | 0 | 2.16518E-08 | 1.09348E-12 | 3.96907E-17 | 1.7707E-21 | 3.0135E-26 | 7.48178E-30 |
| 33 | 0.339337 | 4.68446E-09 | 3.23507E-12 | -2.77057E-18 | 4.5485E-21 | -1.83005E-25 | 1.21371E-29 |
| 36 | 0 | -1.70958E-08 | 6.31731E-13 | -3.15858E-17 | 9.57027E-22 | -2.98216E-26 | -6.55478E-31 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, with sign |  | -0.25 |  | 0.001 | printed | text in front of table 4 |
| image | paraxial image behind the last surface |  | 11.204291 | mm | 0.05 | printed | WD, head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: a quarter of the printed 0.75 at the wafer.
- Field: half of the printed diameter of the image circle.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of less than 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
