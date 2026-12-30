# Camera lens, 7 elements, 4.59 mm

- lens: US12353056B2/example-5
- source: US12353056B2
- example: Example 5, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.59
- f_number: not given
- half_field_deg: 46.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 7 elements and 14 aspheric surfaces. The focal length is 4.59 mm, with a half field of 46.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/2 for drawings.
- Half field: 46.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.9413 | 0.6799 | 1.544 / 56 | element 1, asphere |
| 2 | 5.4697 | 0.107 | air | asphere |
| 3 | 8.7156 | 0.22 | 1.671 / 19.2 | element 2, asphere |
| 4 | 5.063 | 0.1698 | air | asphere |
| 5 | 10.6084 | 0.3491 | 1.535 / 55.7 | element 3, asphere |
| 6 | -32.4781 | 0.2922 | air | asphere |
| 7 | -11.766 | 0.22 | 1.671 / 19.2 | element 4, asphere |
| 8 | 315.1824 | 0.2787 | air | asphere |
| 9 | 4.75 | 0.22 | 1.614 / 25.9 | element 5, asphere |
| 10 | 4.7 | 0.371 | air | asphere |
| 11 | 6.2257 | 0.4026 | 1.567 / 37.4 | element 6, asphere |
| 12 | -5.1805 | 0.7631 | air | asphere |
| 13 | 15.9887 | 0.5117 | 1.535 / 55.7 | element 7, asphere |
| 14 | 1.6921 | 0.2 | air | asphere |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.605 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.89 | 2.174E-02 | 5.186E-02 | -2.024E-01 | 2.661E-01 | 6.342E-01 | -3.462E+00 | 7.29E+00 |
| 2 | -38.268 | -1.955E-02 | 9.062E-02 | -5.474E-01 | 1.903E+00 | -4.313E+00 | 6.794E+00 | -7.841E+00 |
| 3 | 15.522 | -6.417E-02 | 3.09E-01 | -2.63E+00 | 1.596E+01 | -6.353E+01 | 1.73E+02 | -3.322E+02 |
| 4 | 13.882 | -1.825E-02 | -1.12E-01 | 6.281E-01 | 2.822E+00 | -4.713E+01 | 2.639E+02 | -8.711E+02 |
| 5 | 9.426 | -8.576E-03 | -7.135E-02 | 1.919E+00 | -2.157E+01 | 1.398E+02 | -5.872E+02 | 1.69E+03 |
| 6 | -35.186 | -1.644E-02 | -1.209E-01 | 1.689E+00 | -1.239E+01 | 5.669E+01 | -1.767E+02 | 3.921E+02 |
| 7 | 43.011 | -1.177E-01 | 5.11E-02 | -1.487E+00 | 1.744E+01 | -9.895E+01 | 3.532E+02 | -8.575E+02 |
| 8 | 99 | -1.516E-01 | 4.187E-01 | -2.222E+00 | 9.632E+00 | -3.099E+01 | 7.192E+01 | -1.207E+02 |
| 9 | -31.843 | -2.41E-01 | 6.818E-01 | -3.292E+00 | 1.239E+01 | -3.198E+01 | 5.746E+01 | -7.372E+01 |
| 10 | 0.72 | -2.499E-01 | 2.033E-01 | -4.528E-01 | 1.453E+00 | -3.385E+00 | 5.319E+00 | -5.833E+00 |
| 11 | 5.354 | -1.833E-03 | -6.412E-02 | 1.306E-01 | -1.865E-01 | 2.058E-01 | -1.887E-01 | 1.31E-01 |
| 12 | -6.472 | 3.875E-02 | 2.928E-02 | -1.125E-01 | 2.311E-01 | -2.804E-01 | 2.097E-01 | -1.037E-01 |
| 13 | -1.196 | -2.006E-01 | 8.849E-02 | -1.217E-02 | -6.228E-03 | 4.165E-03 | -1.254E-03 | 2.398E-04 |
| 14 | -5.061 | -1.217E-01 | 7.183E-02 | -3.07E-02 | 9.758E-03 | -2.339E-03 | 4.252E-04 | -5.899E-05 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | -9.243E+00 | 7.75E+00 | -4.408E+00 | 1.686E+00 | -4.161E-01 | 5.988E-02 | -3.818E-03 |
| 2 | 6.918E+00 | -4.793E+00 | 2.597E+00 | -1.056E+00 | 2.978E-01 | -5.108E-02 | 3.968E-03 |
| 3 | 4.573E+02 | -4.533E+02 | 3.211E+02 | -1.588E+02 | 5.208E+01 | -1.019E+01 | 9.018E-01 |
| 4 | 1.9E+03 | -2.847E+03 | 2.955E+03 | -2.089E+03 | 9.611E+02 | -2.594E+02 | 3.116E+01 |
| 5 | -3.427E+03 | 4.949E+03 | -5.065E+03 | 3.59E+03 | -1.675E+03 | 4.627E+02 | -5.732E+01 |
| 6 | -6.333E+02 | 7.486E+02 | -6.421E+02 | 3.892E+02 | -1.58E+02 | 3.854E+01 | -4.263E+00 |
| 7 | 1.464E+03 | -1.78E+03 | 1.535E+03 | -9.19E+02 | 3.632E+02 | -8.53E+01 | 9.018E+00 |
| 8 | 1.471E+02 | -1.3E+02 | 8.233E+01 | -3.638E+01 | 1.064E+01 | -1.852E+00 | 1.45E-01 |
| 9 | 6.847E+01 | -4.612E+01 | 2.228E+01 | -7.508E+00 | 1.674E+00 | -2.214E-01 | 1.313E-02 |
| 10 | 4.576E+00 | -2.586E+00 | 1.042E+00 | -2.909E-01 | 5.332E-02 | -5.754E-03 | 2.765E-04 |
| 11 | -6.457E-02 | 2.211E-02 | -5.194E-03 | 8.201E-04 | -8.314E-05 | 4.889E-06 | -1.269E-07 |
| 12 | 3.536E-02 | -8.486E-03 | 1.434E-03 | -1.671E-04 | 1.281E-05 | -5.809E-07 | 1.181E-08 |
| 13 | -3.169E-05 | 2.973E-06 | -1.984E-07 | 9.238E-09 | -2.856E-10 | 5.279E-12 | -4.418E-14 |
| 14 | 6.276E-06 | -5.089E-07 | 3.085E-08 | -1.348E-09 | 3.991E-11 | -7.126E-13 | 5.772E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.59 | mm | 0.0184 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Half of the picture diagonal: 5.107 mm.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms go up to A30 and are printed with four digits. This is too coarse for the rim:
  rays more than about 0.7 mm from the axis do not meet sharply.
- **Signs restored:** the text of the patent has lost many minus signs in this aspheric table. These
  terms are printed without a sign and are negative here: surface 1: A14, A18, A22; 2: A12, A16,
  A20, A24; 3: A8, A12, A16, A20, A24, A28; 4: A12, A16, A20, A24, A28; 5: A6, A10, A14, A18, A22,
  A26, A30; 6: A10, A14, A18, A22, A26, A30; 7: A8, A12, A16, A20, A24, A28; 8: A8, A12, A16, A20,
  A24, A28; 9: A8, A12, A16, A20, A24; 10: A12, A16, A20. The signs were calculated: with four
  printed digits only one choice gives a smooth surface, it follows the pattern of the examples
  whose signs are complete, and rays then meet within a few micrometres.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
