# Viewfinder, 9 elements, angular magnification 0.451

- lens: US5124837A/embodiment-3
- source: US5124837A
- example: Embodiment 3 in text.md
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
13 of the surfaces are aspheric. The angular magnification is 0.451.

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
| 6 | -5.03 | 9.08 | air | asphere |
| 7 | 19.032 | 4 | 1.492 / 57.8 | element 4 |
| 8 | -19.032 | 53.51 | air |  |
| 9 | 8.814 | 5.84 | 1.492 / 57.8 | element 5, asphere |
| 10 | -13.535 | 0.48 | air | asphere |
| 11 | -10.286 | 1.5 | 1.585 / 29.3 | element 6, asphere |
| 12 | -61.612 | 11.6 | air | asphere |
| 13 | -8.423 | 1.5 | 1.585 / 29.3 | element 7, asphere |
| 14 | -12.738 | 19.77 | air | asphere |
| 15 | 31.996 | 3 | 1.492 / 57.8 | element 8 |
| 16 | infinity | 17.47 | air |  |
| 17 | 15.667 | 4 | 1.492 / 57.8 | element 9, asphere |
| 18 | -21.208 | 15 | air | asphere |
| 19 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 30 | 1E-03 | 2.5E-03 | -1E-03 | 0 |
| 2 | 20 | -1E-04 | 6.4E-04 | -1.7E-04 | 0 |
| 3 | -52 | -1.64E-04 | -3.19E-05 | 7.73E-07 | -2.92E-08 |
| 4 | -0.1 | 1.83E-04 | -1.74E-05 | -7.95E-07 | -2.54E-09 |
| 6 | -1.1 | 3E-05 | -3E-06 | -1.5E-06 | 0 |
| 9 | 0.0065 | 2.31E-06 | 5.47E-08 | 1.34E-09 | 3.47E-11 |
| 10 | 0.035 | -2.18E-06 | -6.12E-08 | -1.81E-09 | -5.66E-11 |
| 11 | -0.065 | -1.74E-05 | 1.01E-06 | 2.94E-08 | -1.22E-10 |
| 12 | -141.7 | 3.22E-05 | 1.38E-06 | -2.31E-08 | 2.53E-10 |
| 13 | 0.66 | -8.33E-04 | -9.34E-05 | -1.27E-06 | -1.31E-07 |
| 14 | -7.79 | -1.15E-03 | -5.68E-05 | -1.2E-07 | 1.15E-08 |
| 17 | -2.24 | -4.62E-05 | -3.43E-07 | -1.6E-09 | 2.96E-11 |
| 18 | 0.67 | -9.31E-06 | 6.13E-09 | 5.2E-09 | -3.92E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f32_fR | focal length of lens f_32 divided by that of the relay group f_R | surfaces 11 to 12 and 9 to 14 | -0.933 |  | 0.006 | printed | Embodiment 3, conditional values in text.md |
| f33_fR | focal length of lens f_33 divided by that of the relay group f_R | surfaces 13 to 14 and 9 to 14 | -2.132 |  | 0.011 | printed | Embodiment 3, conditional values in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text says that the half angle of view can be 26 degrees in embodiments 3 and 4.
- No magnification is printed; the value is calculated. The eye is put 15 mm behind the last
  surface; the text does not give the distance.
- Letters K, A, B, C and D are the conic constant and the terms of 4th to 10th order; "E4" in the
  table means 10^-4.
- The text prints the thickness of surface 3 as "3 0" and D of surface 11 as "-1 22E10"; 3.0 and
  -1.22E10 are meant.
- C of surface 17 is printed as -1.6 E9; embodiment 1 has +1.6 E9 for the same surface. The printed
  sign is kept.
- With the printed numbers the light leaves with -0.52 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
