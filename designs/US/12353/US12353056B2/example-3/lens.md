# Camera lens, 7 elements, 4.69 mm

- lens: US12353056B2/example-3
- source: US12353056B2
- example: Example 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.69
- f_number: not given
- half_field_deg: 46.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 7 elements and 14 aspheric surfaces. The focal length is 4.69 mm, with a half field of 46.3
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
- Half field: 46.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.9556 | 0.6505 | 1.544 / 56 | element 1, asphere |
| 2 | 6.835 | 0.1115 | air | asphere |
| 3 | 11.3015 | 0.22 | 1.671 / 19.2 | element 2, asphere |
| 4 | 5.1122 | 0.1685 | air | asphere |
| 5 | 8.5613 | 0.316 | 1.535 / 55.7 | element 3, asphere |
| 6 | -113.3678 | 0.3189 | air | asphere |
| 7 | -15.3166 | 0.22 | 1.671 / 19.2 | element 4, asphere |
| 8 | -141.0079 | 0.2777 | air | asphere |
| 9 | 6.3283 | 0.22 | 1.614 / 25.9 | element 5, asphere |
| 10 | 4.063 | 0.3069 | air | asphere |
| 11 | 6.2159 | 0.4633 | 1.567 / 37.4 | element 6, asphere |
| 12 | -3.8296 | 0.7559 | air | asphere |
| 13 | 25.0009 | 0.4808 | 1.535 / 55.7 | element 7, asphere |
| 14 | 1.653 | 0.18 | air | asphere |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.178 | 1.117E-02 | -1.436E-01 | 6.276E-01 | -1.532E+00 | 1.827E+00 | 4.467E-01 | -5.282E+00 |
| 2 | -48.096 | -1.89E-02 | 1.085E-01 | -1.022E+00 | 5.173E+00 | -1.644E+01 | 3.541E+01 | -5.397E+01 |
| 3 | 41.122 | -3.759E-02 | -1.996E-02 | 5.811E-01 | -2.954E+00 | 9.066E+00 | -1.734E+01 | 1.882E+01 |
| 4 | 13.842 | -4.014E-02 | -5.809E-01 | 8.834E+00 | -7.75E+01 | 4.26E+02 | -1.575E+03 | 4.083E+03 |
| 5 | 0 | -5.977E-02 | 9.79E-01 | -1.235E+01 | 9.913E+01 | -5.357E+02 | 2.019E+03 | -5.419E+03 |
| 6 | 0 | -2.542E-02 | -2.039E-03 | 5.145E-01 | -4.76E+00 | 2.181E+01 | -6.116E+01 | 1.124E+02 |
| 7 | 0 | -1.017E-01 | 2.137E-01 | -5.878E-01 | -3.735E+00 | 4.056E+01 | -1.837E+02 | 5.124E+02 |
| 8 | 0 | -9.757E-02 | 4.119E-02 | -5.312E-01 | 3.929E+00 | -1.437E+01 | 3.45E+01 | -5.818E+01 |
| 9 | -32.144 | -1.753E-01 | -3.288E-01 | 2.319E+00 | -6.963E+00 | 1.35E+01 | -1.817E+01 | 1.722E+01 |
| 10 | 0 | -2.244E-01 | -1.698E-01 | 1.177E+00 | -3.049E+00 | 5.149E+00 | -6.119E+00 | 5.21E+00 |
| 11 | 5.34 | 4.125E-02 | -1.872E-01 | 3.707E-01 | -5.642E-01 | 6.228E-01 | -4.995E-01 | 2.904E-01 |
| 12 | -6.079 | 5.888E-02 | -2.315E-02 | 2.338E-02 | -4.179E-02 | 4.88E-02 | -3.964E-02 | 2.246E-02 |
| 13 | 0 | -2.585E-01 | 1.884E-01 | -1.128E-01 | 5.507E-02 | -1.989E-02 | 5.176E-03 | -9.751E-04 |
| 14 | -5.08 | -1.833E-01 | 1.55E-01 | -9.782E-02 | 4.492E-02 | -1.499E-02 | 3.661E-03 | -6.589E-04 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | 9.208E+00 | -9.042E+00 | 5.714E+00 | -2.375E+00 | 6.299E-01 | -9.69E-02 | 6.591E-03 |
| 2 | 5.935E+01 | -4.735E+01 | 2.715E+01 | -1.09E+01 | 2.91E+00 | -4.635E-01 | 3.332E-02 |
| 3 | -5.209E+00 | -1.616E+01 | 2.713E+01 | -2.143E+01 | 9.733E+00 | -2.446E+00 | 2.65E-01 |
| 4 | -7.569E+03 | 1.01E+04 | -9.631E+03 | 6.402E+03 | -2.818E+03 | 7.381E+02 | -8.707E+01 |
| 5 | 1.048E+04 | -1.46E+04 | 1.452E+04 | -1.004E+04 | 4.581E+03 | -1.24E+03 | -1.508E+02 |
| 6 | -1.381E+02 | 1.127E+02 | -5.864E+01 | 1.76E+01 | -2.322E+00 | 0 | 0 |
| 7 | -9.642E+02 | 1.264E+03 | -1.158E+03 | 7.297E+02 | -3.013E+02 | 7.349E+01 | -8.032E+00 |
| 8 | 7.044E+01 | -6.143E+01 | 3.818E+01 | -1.647E+01 | 4.674E+00 | -7.829E-01 | 5.843E-02 |
| 9 | -1.144E+01 | 5.193E+00 | -1.533E+00 | 2.644E-01 | -2.017E-02 | 0 | 0 |
| 10 | -3.182E+00 | 1.379E+00 | -4.135E-01 | 8.203E-02 | -9.887E-03 | 6.022E-04 | -1.028E-05 |
| 11 | -1.223E-01 | 3.711E-02 | -7.989E-03 | 1.187E-03 | -1.155E-04 | 6.608E-06 | -1.686E-07 |
| 12 | -8.888E-03 | 2.467E-03 | -4.783E-04 | 6.344E-05 | -5.488E-06 | 2.791E-07 | -6.329E-09 |
| 13 | 1.34E-04 | -1.346E-05 | 9.766E-07 | -4.993E-08 | 1.706E-09 | -3.501E-11 | 3.262E-13 |
| 14 | 8.76E-05 | -8.562E-06 | 6.061E-07 | -3.018E-08 | 1.001E-09 | -1.982E-11 | 1.772E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.69 | mm | 0.0188 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Half of the picture diagonal: 5.107 mm.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms go up to A30 and are printed with four digits. This is too coarse for the rim:
  rays more than about 0.7 mm from the axis do not meet sharply.
- **Signs restored:** the text of the patent has lost many minus signs in this aspheric table. These
  terms are printed without a sign and are negative here: surface 1: A6, A10, A16, A20, A24, A28; 2:
  A8, A12, A16, A20, A24; 3: A10, A14, A18, A20, A24, A28; 4: A6, A10, A14, A18, A22, A26, A30; 5:
  A8, A12, A16, A20, A24, A28, A30; 6: A10, A14, A18, A22, A26; 7: A10, A14, A18, A22, A26, A30; 8:
  A4, A8, A12, A16, A20, A24, A28; 9: A10, A14, A18, A22; 10: A10, A14, A18. The signs were
  calculated: with four printed digits only one choice gives a smooth surface, it follows the
  pattern of the examples whose signs are complete, and rays then meet within a few micrometres.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
