# Miniature camera lens, 7 elements, 7.6 mm, f/2

- lens: US11460675B2/example-4
- source: US11460675B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.6
- f_number: 2
- half_field_deg: 18.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 7
elements and 16 aspheric surfaces. The focal length is 7.6 mm at f/2, with a half field of 18.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.661 | air |  |
| 2 | 2.485 | 0.723 | 1.5445 / 56.4 | element 1, asphere |
| 3 | 6.983 | 0.052 | air | asphere |
| 4 | 3.638 | 0.248 | 1.6707 / 19.2 | element 2, asphere |
| 5 | 2.656 | 0.151 | air | asphere |
| 6 | 7.272 | 0.65 | 1.5445 / 56.4 | element 3, asphere |
| 7 | 16.316 | 0.343 | air | asphere |
| 8 | 20.488 | 0.362 | 1.5445 / 56.4 | element 4, asphere |
| 9 | 32.109 | 1.181 | air | asphere |
| 10 | infinity | 0.39 | 1.6707 / 19.2 | asphere |
| 11 | infinity | 0.058 | air | asphere |
| 12 | -4.608 | 0.468 | 1.5348 / 55.7 | element 5, asphere |
| 13 | -28.593 | 0.049 | air | asphere |
| 14 | 2.99 | 0.432 | 1.5348 / 55.7 | element 6, asphere |
| 15 | 4.124 | 0.424 | air | asphere |
| 16 | 3.079 | 0.833 | 1.5348 / 55.7 | element 7, asphere |
| 17 | 2.363 | 0.4 | air | asphere |
| 18 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 19 | infinity | 1.203 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.6542 | 3.605E-03 | 4.845E-03 | 2.438E-04 | -6.635E-03 | 8.275E-03 | -4.936E-03 | 1.613E-03 |
| 3 | 0 | -2.208E-02 | 4.662E-02 | -3.533E-02 | 8.881E-03 | 8.245E-03 | -8.521E-03 | 3.505E-03 |
| 4 | -1.103 | -4.583E-02 | 5.26E-02 | -4.22E-02 | 1.397E-02 | 6.543E-03 | -8.381E-03 | 3.502E-03 |
| 5 | -3.129 | -3.092E-03 | 1.648E-02 | -3.428E-02 | 5.852E-02 | -6.35E-02 | 4.275E-02 | -1.7E-02 |
| 6 | 0 | 1.922E-02 | -1.649E-02 | 3.003E-02 | -2.187E-02 | 3.335E-03 | 6.622E-03 | -4.783E-03 |
| 7 | 0 | -1.177E-02 | 2.833E-02 | -5.718E-02 | 7.206E-02 | -5.13E-02 | 1.912E-02 | -2.181E-03 |
| 8 | 0 | -4.389E-02 | 2.911E-03 | -1.163E-02 | 1.459E-02 | -9.492E-03 | 1.146E-03 | 2.123E-03 |
| 9 | 0 | -3.798E-02 | 9.842E-03 | -8.309E-03 | -6.789E-03 | 1.907E-02 | -1.664E-02 | 7.491E-03 |
| 10 | 0 | -7.911E-02 | 3.437E-02 | -1.733E-02 | -9.883E-04 | 6.926E-03 | -4.013E-03 | 1.006E-03 |
| 11 | 0 | -8.547E-02 | 4.806E-02 | -2.641E-02 | 4.863E-03 | 3.372E-03 | -2.488E-03 | 6.954E-04 |
| 12 | 0 | 4.212E-02 | 6.244E-05 | -1.368E-02 | 8.02E-03 | -2.654E-03 | 5.707E-04 | -8.149E-05 |
| 13 | 0 | -1.726E-03 | 1.56E-02 | -9.902E-03 | 2.42E-03 | -2.291E-04 | -1.647E-05 | 6.108E-06 |
| 14 | -1.447 | -2.88E-02 | 1.054E-02 | -6.62E-03 | 2.216E-03 | -4.587E-04 | 5.899E-05 | -4.487E-06 |
| 15 | 0 | -2.852E-03 | -2.414E-03 | -1.523E-03 | 7.357E-04 | -1.544E-04 | 1.813E-05 | -1.209E-06 |
| 16 | -0.9412 | -9.852E-02 | 3.072E-02 | -7.603E-03 | 1.257E-03 | -1.31E-04 | 8.55E-06 | -3.399E-07 |
| 17 | -5.79 | -4.618E-02 | 1.232E-02 | -2.638E-03 | 3.705E-04 | -3.273E-05 | 1.82E-06 | -6.213E-08 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -2.752E-04 | 1.867E-05 |
| 3 | -7.272E-04 | 6.191E-05 |
| 4 | -7.023E-04 | 5.741E-05 |
| 5 | 3.638E-03 | -3.199E-04 |
| 6 | 1.311E-03 | -1.32E-04 |
| 7 | -6.695E-04 | 1.711E-04 |
| 8 | -1.162E-03 | 1.894E-04 |
| 9 | -1.749E-03 | 1.689E-04 |
| 10 | -1.032E-04 | 1.515E-06 |
| 11 | -9.305E-05 | 4.937E-06 |
| 12 | 6.84E-06 | -2.366E-07 |
| 13 | -5.525E-07 | 1.775E-08 |
| 14 | 1.837E-07 | -3.117E-09 |
| 15 | 4.267E-08 | -6.207E-10 |
| 16 | 7.547E-09 | -7.191E-11 |
| 17 | 1.193E-09 | -9.894E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.6 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
