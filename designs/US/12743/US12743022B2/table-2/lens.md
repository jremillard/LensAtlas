# Lithography lens for the i-line, 1:1, large field, design N336a

- lens: US12743022B2/table-2
- source: US12743022B2
- example: Tables 2 and 2A, design N336a, in text.md
- type: lithography, lenses
- elements: 24
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1.0
- numerical_aperture: 0.18
- wavelength_um: 0.3655
- reading: AI

## Description

A lens by Carl Zeiss SMT that copies a whole mask of 104 by 132 mm at its own size with light of
365.5 nm, from the patent "Projection lens, projection exposure apparatus and projection exposure
method". Its two halves are mirror images of each other about the stop.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 365.5 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 55.489 from surface 1.
- Stop: surface 25.
- Aperture: numerical aperture 0.18.
- Field: object heights up to 84.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -200.653 | 6.999 | 1.474477 | asphere |
| 2 | -1010.698 | 13.566 | air |  |
| 3 | 981.347 | 46.056 | 1.474477 | asphere |
| 4 | -211.18 | 1 | air |  |
| 5 | 723.111 | 31.131 | 1.579164 |  |
| 6 | -390.169 | 10.634 | air |  |
| 7 | 226.903 | 24.328 | 1.619068 |  |
| 8 | 1049.072 | 18.797 | air |  |
| 9 | 147113.888 | 7 | 1.474477 |  |
| 10 | 129.093 | 65.38 | air |  |
| 11 | -295.363 | 12.745 | 1.474477 |  |
| 12 | -149.865 | 31.821 | air | asphere |
| 13 | -148.623 | 6.999 | 1.474477 |  |
| 14 | 211.535 | 29.11 | air |  |
| 15 | -670.286 | 15.987 | 1.474477 | asphere |
| 16 | -225.414 | 19.748 | air |  |
| 17 | -98.051 | 6.999 | 1.619068 |  |
| 18 | 1454.493 | 6.703 | air |  |
| 19 | -4835.846 | 31.764 | 1.474477 |  |
| 20 | -146.129 | 1 | air |  |
| 21 | -1139.947 | 25.367 | 1.474477 |  |
| 22 | -196.15 | 1 | air |  |
| 23 | 1706.555 | 27.385 | 1.474477 |  |
| 24 | -243.157 | 2.999 | air |  |
| 25 | infinity | 2.999 | air | aperture stop |
| 26 | 243.157 | 27.385 | 1.474477 |  |
| 27 | -1706.555 | 1 | air |  |
| 28 | 196.15 | 25.367 | 1.474477 |  |
| 29 | 1139.947 | 1 | air |  |
| 30 | 146.129 | 31.764 | 1.474477 |  |
| 31 | 4835.846 | 6.703 | air |  |
| 32 | -1454.493 | 6.999 | 1.619068 |  |
| 33 | 98.051 | 19.748 | air |  |
| 34 | 225.414 | 15.987 | 1.474477 |  |
| 35 | 670.286 | 29.11 | air | asphere |
| 36 | -211.535 | 6.999 | 1.474477 |  |
| 37 | 148.623 | 31.821 | air |  |
| 38 | 149.865 | 12.745 | 1.474477 | asphere |
| 39 | 295.363 | 65.38 | air |  |
| 40 | -129.093 | 7 | 1.474477 |  |
| 41 | -147113.888 | 18.797 | air |  |
| 42 | -1049.072 | 24.328 | 1.619068 |  |
| 43 | -226.903 | 10.634 | air |  |
| 44 | 390.169 | 31.131 | 1.579164 |  |
| 45 | -723.111 | 1 | air |  |
| 46 | 211.18 | 46.056 | 1.474477 |  |
| 47 | -981.347 | 13.566 | air | asphere |
| 48 | 1010.698 | 6.999 | 1.474477 |  |
| 49 | 200.653 | 55.489 | air | asphere |

Materials with their indices at 365.5, 364.5 and 366.5 nm: SILUV (fused silica) 1.474477 / 1.474623
/ 1.474332; LF5 1.619068 / 1.619457 / 1.618683; LLF1 1.579164 / 1.579477 / 1.578854.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.556817E-07 | -3.056346E-11 | 1.29767E-15 | 8.491171E-20 | -1.895677E-23 | 1.221464E-27 |
| 3 | 0 | -7.751526E-08 | 2.390564E-11 | -2.332133E-15 | 1.084662E-19 | -2.29516E-24 | 1.168621E-29 |
| 12 | 0 | 1.152818E-07 | 1.738212E-12 | 3.881138E-16 | -6.298423E-20 | 1.244399E-23 | -1.244426E-27 |
| 15 | 0 | 1.106397E-07 | 2.636125E-12 | 2.560794E-17 | 5.839551E-21 | -2.068605E-24 | 2.626725E-28 |
| 35 | 0 | -1.106397E-07 | -2.636125E-12 | -2.560794E-17 | -5.839551E-21 | 2.068605E-24 | -2.626725E-28 |
| 38 | 0 | -1.152818E-07 | -1.738212E-12 | -3.881138E-16 | 6.298423E-20 | -1.244399E-23 | 1.244426E-27 |
| 47 | 0 | 7.751526E-08 | -2.390564E-11 | 2.332133E-15 | -1.084662E-19 | 2.29516E-24 | -1.168621E-29 |
| 49 | 0 | -1.556817E-07 | 3.056346E-11 | -1.29767E-15 | -8.491171E-20 | 1.895677E-23 | -1.221464E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | lateral magnification |  | -1 |  | 0.0001 | printed | Table 7 |
| bf | paraxial image distance from the last surface |  | 55.489 | mm | 0.03 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced in space, points on the axis and 42, 60 and 84 mm from it are sharp to 0.020 waves rms or
  better after focusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
