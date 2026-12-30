# Viewfinder, 9 elements, angular magnification 0.435

- lens: US5124837A/embodiment-4
- source: US5124837A
- example: Embodiment 4 in text.md
- type: viewfinder
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 26
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Ricoh Company, Ltd. from the patent "Finder of real image type". It has 9 elements,
11 of the surfaces are aspheric. The angular magnification is 0.435.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 26 degrees.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.654 | 1.8 | 1.585 / 29.3 | element 1, asphere |
| 2 | -21.789 | 1 | air | asphere |
| 3 | 77.474 | 3 | 1.492 / 57.8 | element 2, asphere |
| 4 | -7.238 | 1.8 | air | asphere |
| 5 | -9.851 | 2.26 | 1.492 / 57.8 | element 3 |
| 6 | -5.03 | 8.86 | air | asphere |
| 7 | 19.38 | 3.64 | 1.492 / 57.8 | element 4 |
| 8 | -19.38 | 54.9 | air |  |
| 9 | 9.851 | 6.2 | 1.48749 / 70.21 | element 5 |
| 10 | -14.421 | 0.95 | air |  |
| 11 | -10.392 | 1.5 | 1.585 / 29.3 | element 6, asphere |
| 12 | -32.328 | 15.15 | air | asphere |
| 13 | -4.029 | 1.72 | 1.585 / 29.3 | element 7, asphere |
| 14 | -5.454 | 14.98 | air | asphere |
| 15 | 31.996 | 3 | 1.492 / 57.8 | element 8 |
| 16 | infinity | 17.47 | air |  |
| 17 | 15.667 | 4 | 1.492 / 57.8 | element 9, asphere |
| 18 | -21.208 | 15 | air | asphere |
| 19 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 30 | 2.5E-03 | -1E-03 | 0 | 0 |
| 2 | 20 | -1E-04 | 6.4E-04 | -1.7E-04 | 0 |
| 3 | -50 | -1.6E-04 | -3.2E-05 | 8E-07 | 0 |
| 4 | -0.1 | 1.8E-04 | -1.7E-05 | -8E-07 | 0 |
| 6 | -1.1 | 3E-05 | -3E-06 | -1.5E-06 | 0 |
| 11 | 0.1 | -2.9E-05 | 9.7E-07 | 2.9E-08 | -4.2E-10 |
| 12 | -7.5 | 2.3E-05 | 8.3E-07 | -7.1E-09 | -4.2E-10 |
| 13 | 0.2 | 1.5E-03 | -3.4E-05 | -2.4E-06 | 1.8E-08 |
| 14 | -2.9 | -1.1E-03 | -1.5E-05 | -8.3E-07 | 3E-09 |
| 17 | -2.1 | -4.3E-05 | -3.4E-07 | 1E-09 | 0 |
| 18 | 0.8 | -1.2E-05 | 1E-08 | 6E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f32_fR | focal length of lens f_32 divided by that of the relay group f_R | surfaces 11 to 12 and 9 to 14 | -1.167 |  | 0.006 | printed | Embodiment 4, conditional values in text.md |
| f33_fR | focal length of lens f_33 divided by that of the relay group f_R | surfaces 13 to 14 and 9 to 14 | -2.065 |  | 0.011 | printed | Embodiment 4, conditional values in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms are printed with two digits only. The light that leaves 2 mm beside the axis
  differs by 5.6 dioptres from the light at the axis (0.5 mm: 0.1), so a term may be misprinted; no
  single change is proven.
- Field: the text says that the half angle of view can be 26 degrees in embodiments 3 and 4.
- No magnification is printed; the value is calculated. The eye is put 15 mm behind the last
  surface; the text does not give the distance.
- Letters K, A, B, C and D are the conic constant and the terms of 4th to 10th order; "E4" in the
  table means 10^-4.
- With the printed numbers the light leaves with -0.95 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
