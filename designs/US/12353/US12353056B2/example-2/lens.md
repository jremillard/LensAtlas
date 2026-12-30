# Camera lens, 7 elements, 4.69 mm

- lens: US12353056B2/example-2
- source: US12353056B2
- example: Example 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.69
- f_number: not given
- half_field_deg: 46.15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 7 elements and 14 aspheric surfaces. The focal length is 4.69 mm, with a half field of 46.15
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
- Half field: 46.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0035 | 0.6245 | 1.544 / 56 | element 1, asphere |
| 2 | 7.9396 | 0.1 | air | asphere |
| 3 | 12.3844 | 0.22 | 1.671 / 19.2 | element 2, asphere |
| 4 | 5.0156 | 0.1897 | air | asphere |
| 5 | 15.9371 | 0.3317 | 1.535 / 55.7 | element 3, asphere |
| 6 | -12.9628 | 0.3198 | air | asphere |
| 7 | -16.5044 | 0.22 | 1.671 / 19.2 | element 4, asphere |
| 8 | 127.018 | 0.3096 | air | asphere |
| 9 | 5.8944 | 0.22 | 1.635 / 24 | element 5, asphere |
| 10 | 3.8803 | 0.328 | air | asphere |
| 11 | 6.2741 | 0.4233 | 1.567 / 37.4 | element 6, asphere |
| 12 | -3.6294 | 0.8348 | air | asphere |
| 13 | 46.3653 | 0.4 | 1.544 / 56 | element 7, asphere |
| 14 | 1.805 | 0.1685 | air | asphere |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.24 | 2E-02 | 8.515E-02 | -4.58E-01 | 1.402E+00 | -2.529E+00 | 2.242E+00 | 5.602E-01 |
| 2 | -42.284 | -3.95E-02 | 3.502E-01 | -2.933E+00 | 1.572E+01 | -5.655E+01 | 1.416E+02 | -2.526E+02 |
| 3 | 48.97 | -5.59E-02 | 5.559E-01 | -5.608E+00 | 3.756E+01 | -1.67E+02 | 5.118E+02 | -1.109E+03 |
| 4 | 13.917 | 4.921E-03 | -5.02E-01 | 6.363E+00 | -4.838E+01 | 2.443E+02 | -8.517E+02 | 2.099E+03 |
| 5 | 0 | 4.373E-02 | -1.209E+00 | 1.332E+01 | -9.342E+01 | 4.391E+02 | -1.436E+03 | 3.346E+03 |
| 6 | 0 | -3.431E-02 | 1.192E-01 | -1.101E+00 | 5.542E+00 | -1.78E+01 | 3.847E+01 | -5.728E+01 |
| 7 | 0 | -3.339E-02 | -7.503E-01 | 7.422E+00 | -4.621E+01 | 1.926E+02 | -5.616E+02 | 1.174E+03 |
| 8 | 0 | -8.198E-02 | 6.763E-02 | -1.952E-01 | 3.983E-01 | -4.968E-01 | -1.47E-01 | 1.787E+00 |
| 9 | -30.646 | -1.689E-01 | -1.21E-01 | 9.331E-01 | -2.211E+00 | 3.306E+00 | -3.597E+00 | 2.976E+00 |
| 10 | 0 | -2.13E-01 | -1.861E-01 | 1.214E+00 | -3.253E+00 | 5.909E+00 | -7.74E+00 | 7.366E+00 |
| 11 | 5.284 | 4.55E-02 | -1.916E-01 | 3.547E-01 | -5.326E-01 | 6.024E-01 | -5.016E-01 | 3.029E-01 |
| 12 | -6.548 | 8.559E-02 | -5.162E-02 | -2.929E-03 | 5.305E-02 | -6.718E-02 | 4.578E-02 | -2.011E-02 |
| 13 | 0 | -1.912E-01 | 1.034E-01 | -4.934E-02 | 2.278E-02 | -8.18E-03 | 2.08E-03 | -3.716E-04 |
| 14 | -5 | -1.416E-01 | 9.932E-02 | -5.611E-02 | 2.468E-02 | -8.248E-03 | 2.072E-03 | -3.899E-04 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | -4.221E+00 | 5.729E+00 | -4.385E+00 | 2.114E+00 | -6.383E-01 | 1.107E-01 | -8.434E-03 |
| 2 | 3.246E+02 | -3.009E+02 | 1.992E+02 | -9.177E+01 | 2.793E+01 | -5.047E+00 | 4.098E-01 |
| 3 | 1.723E+03 | -1.923E+03 | 1.527E+03 | -8.411E+02 | 3.054E+02 | -6.567E+01 | 6.333E+00 |
| 4 | -3.701E+03 | 4.677E+03 | -4.194E+03 | 2.602E+03 | -1.061E+03 | 2.552E+02 | -2.744E+01 |
| 5 | -5.619E+03 | 6.806E+03 | -5.885E+03 | 3.537E+03 | -1.401E+03 | 3.287E+02 | -3.451E+01 |
| 6 | 5.916E+01 | -4.177E+01 | 1.929E+01 | -5.266E+00 | 6.444E-01 | 0 | 0 |
| 7 | -1.777E+03 | 1.951E+03 | -1.535E+03 | 8.441E+02 | -3.076E+02 | 6.677E+01 | -6.533E+00 |
| 8 | -3.281E+00 | 3.244E+00 | -1.94E+00 | 6.926E-01 | -1.298E-01 | 6.723E-03 | 9.094E-04 |
| 9 | -1.862E+00 | 8.42E-01 | -2.55E-01 | 4.558E-02 | -3.602E-03 | 0 | 0 |
| 10 | -5.081E+00 | 2.52E+00 | -8.846E-01 | 2.137E-01 | -3.373E-02 | 3.126E-03 | -1.289E-04 |
| 11 | -1.319E-01 | 4.116E-02 | -9.085E-03 | 1.38E-03 | -1.369E-04 | 7.981E-06 | -2.071E-07 |
| 12 | 6.084E-03 | -1.302E-03 | 1.976E-04 | -2.092E-05 | 1.478E-06 | -6.3E-08 | 1.235E-09 |
| 13 | 4.707E-05 | -4.232E-06 | 2.672E-07 | -1.149E-08 | 3.166E-10 | -4.931E-12 | 3.163E-14 |
| 14 | 5.476E-05 | -5.688E-06 | 4.295E-07 | -2.285E-08 | 8.104E-10 | -1.716E-11 | 1.64E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.69 | mm | 0.0188 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Half of the picture diagonal: 5.107 mm.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms go up to A30 and are printed with four digits. This is too coarse for the rim:
  rays more than about 0.7 mm from the axis do not meet sharply.
- **Conic constant of surface 14:** printed as 0.000. This cannot be, since rays would miss the
  surface. The neighbouring examples have -4.918 and -5.080, so -5.0 is used here. It is an
  estimate.
- **Signs restored:** the text of the patent has lost many minus signs in this aspheric table. These
  terms are printed without a sign and are negative here: surface 1: A8, A12, A18, A22, A26, A30; 2:
  A8, A12, A16, A20, A24, A28; 3: A8, A12, A16, A20, A24, A28; 4: A10, A14, A18, A22, A26, A30; 5:
  A6, A10, A14, A18, A22, A26, A30; 6: A8, A12, A16, A20, A24; 7: A10, A14, A18, A22, A26, A30; 8:
  A4, A8, A12, A14, A18, A22, A26; 9: A10, A14, A18; 10: A10, A14, A18. The signs were calculated:
  with four printed digits only one choice gives a smooth surface, it follows the pattern of the
  examples whose signs are complete, and rays then meet within a few micrometres.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
