# Viewfinder, 7 elements, angular magnification 0.662

- lens: US5124837A/embodiment-2
- source: US5124837A
- example: Embodiment 2 in text.md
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
8 of the surfaces are aspheric. The angular magnification is 0.662.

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
| 2 | -7.238 | 14.51 | air | asphere |
| 3 | 19.38 | 3.64 | 1.492 / 57.8 | element 2 |
| 4 | -19.38 | 54.9 | air |  |
| 5 | 9.851 | 6.2 | 1.48749 / 70.21 | element 3 |
| 6 | -14.421 | 0.95 | air |  |
| 7 | -10.392 | 1.5 | 1.585 / 29.3 | element 4, asphere |
| 8 | -32.328 | 15.15 | air | asphere |
| 9 | -4.029 | 1.72 | 1.585 / 29.3 | element 5, asphere |
| 10 | -5.454 | 14.98 | air | asphere |
| 11 | 31.996 | 3 | 1.492 / 57.8 | element 6 |
| 12 | infinity | 17.47 | air |  |
| 13 | 15.667 | 4 | 1.492 / 57.8 | element 7, asphere |
| 14 | -21.208 | 15 | air | asphere |
| 15 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -50 | -1.6E-04 | -3.2E-05 | 8E-07 | 0 |
| 2 | -0.1 | 1.8E-04 | -1.7E-05 | -8E-07 | 0 |
| 7 | 0.1 | -2.9E-05 | 9.7E-07 | 2.9E-08 | -4.2E-10 |
| 8 | -7.5 | 2.3E-05 | 8.3E-07 | -7.1E-09 | -4.2E-10 |
| 9 | 0.2 | 1.5E-03 | -3.4E-05 | -2.4E-06 | -1.8E-08 |
| 10 | -2.9 | -1.1E-03 | -1.5E-05 | -8.3E-07 | 3E-09 |
| 13 | -2.1 | -4.3E-05 | -3.4E-07 | 1.9E-09 | 0 |
| 14 | 0.8 | -1.2E-05 | 1E-08 | 6E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f32_fR | focal length of lens f_32 divided by that of the relay group f_R | surfaces 7 to 8 and 5 to 10 | -1.167 |  | 0.006 | printed | Embodiment 2, conditional values in text.md |
| f33_fR | focal length of lens f_33 divided by that of the relay group f_R | surfaces 9 to 10 and 5 to 10 | -2.065 |  | 0.011 | printed | Embodiment 2, conditional values in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms are printed with two digits only. The light that leaves 2 mm beside the axis
  differs by 5.4 dioptres from the light at the axis (0.5 mm: 0.1), so a term may be misprinted; no
  single change is proven.
- No magnification is printed; the value is calculated. The eye is put 15 mm behind the last
  surface; the text does not give the distance.
- Letters K, A, B, C and D are the conic constant and the terms of 4th to 10th order; "E4" in the
  table means 10^-4.
- r_1 is printed as -77.474. Embodiment 4 has the same lens as its surface 3 with +77.474, and only
  with +77.474 the light leaves with nearly the same dioptres as there (-0.95; -7.2 with the minus
  sign). +77.474 is used.
- With the printed numbers the light leaves with -0.95 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
