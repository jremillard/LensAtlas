# Camera lens, 7 elements, 4.63 mm

- lens: US12353056B2/example-6
- source: US12353056B2
- example: Example 6, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.63
- f_number: not given
- half_field_deg: 46.35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 7 elements and 14 aspheric surfaces. The focal length is 4.63 mm, with a half field of 46.35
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
- Half field: 46.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.9231 | 0.6946 | 1.544 / 56 | element 1, asphere |
| 2 | 5.6905 | 0.1001 | air | asphere |
| 3 | 7.9596 | 0.22 | 1.671 / 19.2 | element 2, asphere |
| 4 | 4.4687 | 0.1585 | air | asphere |
| 5 | 10.7047 | 0.3226 | 1.535 / 55.7 | element 3, asphere |
| 6 | -29.2387 | 0.2937 | air | asphere |
| 7 | -11.3596 | 0.22 | 1.671 / 19.2 | element 4, asphere |
| 8 | -68.6463 | 0.2904 | air | asphere |
| 9 | 5.142 | 0.22 | 1.614 / 25.9 | element 5, asphere |
| 10 | 4.7713 | 0.3713 | air | asphere |
| 11 | 6.1977 | 0.412 | 1.567 / 37.4 | element 6, asphere |
| 12 | -5.7288 | 0.81 | air | asphere |
| 13 | 18.7357 | 0.5374 | 1.535 / 55.7 | element 7, asphere |
| 14 | 1.6676 | 0.2 | air | asphere |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.5394 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.841 | 1.772E-02 | 8.446E-02 | -4.393E-01 | 1.437E+00 | -3.131E+00 | 4.644E+00 | -4.761E+00 |
| 2 | -39.339 | -3.101E-02 | 1.602E-01 | -1.057E+00 | 4.631E+00 | -1.38E+01 | 2.903E+01 | -4.418E+01 |
| 3 | 20.061 | -5.988E-02 | 1.17E-01 | -5.968E-01 | 4.13E+00 | -1.838E+01 | 5.384E+01 | -1.088E+02 |
| 4 | 12.853 | -2.989E-02 | -3.397E-02 | 3.516E-01 | 7.408E-01 | -1.403E+01 | 6.724E+01 | -1.864E+02 |
| 5 | 18.025 | -4.765E-02 | 9.203E-01 | -1.313E+01 | 1.119E+02 | -6.203E+02 | 2.357E+03 | -6.333E+03 |
| 6 | -99 | -9.035E-03 | -3.539E-01 | 4.491E+00 | -3.374E+01 | 1.656E+02 | -5.615E+02 | 1.356E+03 |
| 7 | 43.687 | -1.12E-01 | 1.226E-01 | 1.021E-01 | -6.074E+00 | 4.159E+01 | -1.573E+02 | 3.847E+02 |
| 8 | -99 | -1.121E-01 | 1.764E-02 | 8.146E-01 | -5.948E+00 | 2.348E+01 | -6.107E+01 | 1.107E+02 |
| 9 | -28.613 | -1.637E-01 | 6.907E-02 | -2.576E-01 | 2.337E+00 | -8.806E+00 | 1.931E+01 | -2.797E+01 |
| 10 | 0.963 | -1.945E-01 | -7.987E-02 | 6.5E-01 | -1.55E+00 | 2.342E+00 | -2.437E+00 | 1.747E+00 |
| 11 | 5.362 | 1.397E-02 | -8.424E-02 | 1.495E-01 | -2.272E-01 | 2.712E-01 | -2.473E-01 | 1.629E-01 |
| 12 | -5.873 | 4.292E-02 | 4.424E-02 | -1.606E-01 | 2.749E-01 | -2.923E-01 | 2.015E-01 | -9.445E-02 |
| 13 | -0.124 | -1.952E-01 | 8.606E-02 | -1.347E-02 | -4.322E-03 | 3.156E-03 | -9.361E-04 | 1.731E-04 |
| 14 | -5.639 | -1.121E-01 | 6.581E-02 | -2.859E-02 | 9.215E-03 | -2.187E-03 | 3.798E-04 | -4.857E-05 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | 3.377E+00 | -1.628E+00 | 5.077E-01 | -8.941E-02 | 4.473E-03 | 1.106E-03 | -1.477E-04 |
| 2 | 4.908E+01 | -3.97E+01 | 2.308E+01 | -9.365E+00 | 2.515E+00 | -4.009E-01 | 2.871E-02 |
| 3 | 1.559E+02 | -1.601E+02 | 1.173E+02 | -6.001E+01 | 2.038E+01 | -4.131E+00 | 3.786E-01 |
| 4 | 3.428E+02 | -4.386E+02 | 3.955E+02 | -2.479E+02 | 1.033E+02 | -2.581E+01 | 2.932E+00 |
| 5 | 1.222E+04 | -1.697E+04 | 1.682E+04 | -1.16E+04 | 5.281E+03 | -1.428E+03 | 1.735E+02 |
| 6 | -2.365E+03 | 2.979E+03 | -2.683E+03 | 1.682E+03 | -6.958E+02 | 1.707E+02 | -1.878E+01 |
| 7 | -6.429E+02 | 7.493E+02 | -6.085E+02 | 3.37E+02 | -1.21E+02 | 2.529E+01 | -2.318E+00 |
| 8 | -1.43E+02 | 1.326E+02 | -8.751E+01 | 4.012E+01 | -1.214E+01 | 2.175E+00 | -1.748E-01 |
| 9 | 2.81E+01 | -1.992E+01 | 9.929E+00 | -3.403E+00 | 7.624E-01 | -1.004E-01 | 5.887E-03 |
| 10 | -8.275E-01 | 2.269E-01 | -1.47E-02 | -1.268E-02 | 4.699E-03 | -7.031E-04 | 4.095E-05 |
| 11 | -7.559E-02 | 2.454E-02 | -5.52E-03 | 8.412E-04 | -8.281E-05 | 4.752E-06 | -1.207E-07 |
| 12 | 3.104E-02 | -7.244E-03 | 1.197E-03 | -1.371E-04 | 1.034E-05 | -4.626E-07 | 9.294E-09 |
| 13 | -2.191E-05 | 1.957E-06 | -1.236E-07 | 5.423E-09 | -1.573E-10 | 2.715E-12 | -2.114E-14 |
| 14 | 4.615E-06 | -3.274E-07 | 1.723E-08 | -6.558E-10 | 1.71E-11 | -2.727E-13 | 1.996E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.63 | mm | 0.0185 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Half of the picture diagonal: 5.107 mm.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms go up to A30 and are printed with four digits. This is too coarse for the rim:
  rays more than about 0.7 mm from the axis do not meet sharply.
- **Signs restored:** the text of the patent has lost many minus signs in this aspheric table. These
  terms are printed without a sign and are negative here: surface 2: A8; 5: A8. The signs were
  calculated: with four printed digits only one choice gives a smooth surface, it follows the
  pattern of the examples whose signs are complete, and rays then meet within a few micrometres.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
