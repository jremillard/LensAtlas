# Viewfinder, 7 elements, angular magnification 0.685

- lens: US5124837A/embodiment-1
- source: US5124837A
- example: Embodiment 1 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Ricoh Company, Ltd. from the patent "Finder of real image type". It has 7 elements,
10 of the surfaces are aspheric. The angular magnification is 0.685.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.474 | 3 | 1.492 / 57.8 | element 1, asphere |
| 2 | -7.238 | 14.73 | air | asphere |
| 3 | 19.032 | 4 | 1.492 / 57.8 | element 2 |
| 4 | -19.032 | 53.51 | air |  |
| 5 | 8.814 | 5.84 | 1.492 / 57.8 | element 3, asphere |
| 6 | -13.535 | 0.48 | air | asphere |
| 7 | -10.286 | 1.5 | 1.585 / 29.3 | element 4, asphere |
| 8 | -61.612 | 11.6 | air | asphere |
| 9 | -8.423 | 1.5 | 1.585 / 29.3 | element 5, asphere |
| 10 | -12.738 | 19.77 | air | asphere |
| 11 | 31.996 | 3 | 1.492 / 57.8 | element 6 |
| 12 | infinity | 17.47 | air |  |
| 13 | 15.667 | 4 | 1.492 / 57.8 | element 7, asphere |
| 14 | -21.208 | 15 | air | asphere |
| 15 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -52 | -1.64E-04 | -3.19E-05 | 7.73E-07 | -2.92E-08 |
| 2 | -0.1 | 1.83E-04 | -1.74E-05 | -7.95E-07 | -2.54E-09 |
| 5 | 0.0065 | 2.31E-06 | 5.47E-08 | 1.34E-09 | 3.47E-11 |
| 6 | 0.035 | -2.18E-06 | -6.12E-08 | -1.81E-09 | -5.66E-11 |
| 7 | -0.065 | -1.74E-05 | 1.01E-06 | 2.94E-08 | -1.22E-10 |
| 8 | -141.7 | 3.22E-05 | 1.38E-06 | -2.31E-08 | 2.53E-10 |
| 9 | 0.66 | -8.33E-04 | -9.34E-05 | -1.27E-06 | -1.31E-07 |
| 10 | -7.79 | -1.15E-03 | -5.68E-05 | -1.2E-07 | 1.15E-08 |
| 13 | -2.24 | -4.62E-05 | -3.43E-07 | 1.6E-09 | 2.96E-11 |
| 14 | 0.67 | -9.31E-06 | 6.13E-09 | 5.2E-09 | -3.92E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f32_fR | focal length of lens f_32 divided by that of the relay group f_R | surfaces 7 to 8 and 5 to 10 | -0.933 |  | 0.006 | printed | Embodiment 1, conditional values in text.md |
| f33_fR | focal length of lens f_33 divided by that of the relay group f_R | surfaces 9 to 10 and 5 to 10 | -2.132 |  | 0.011 | printed | Embodiment 1, conditional values in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- No magnification is printed; the value is calculated. The eye is put 15 mm behind the last
  surface; the text does not give the distance.
- Letters K, A, B, C and D are the conic constant and the terms of 4th to 10th order; "E4" in the
  table means 10^-4.
- r_1 is printed as -77.474. Embodiment 3 has the same lens as its surface 3 with +77.474, and only
  with +77.474 the light leaves with nearly the same dioptres as there (-0.51; -7.2 with the minus
  sign). +77.474 is used.
- With the printed numbers the light leaves with -0.51 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
