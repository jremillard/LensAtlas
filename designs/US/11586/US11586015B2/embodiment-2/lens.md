# Miniature camera lens, 6 elements, 2.92 mm

- lens: US11586015B2/embodiment-2
- source: US11586015B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.92
- f_number: not given
- half_field_deg: 39.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and
electronic device comprising same". It has 6 elements and 11 aspheric surfaces. The focal length is
2.92 mm, with a half field of 39.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 39.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | 1.65038 / 21.52 | element 1, asphere |
| 2 | 11.871 | 0.025 | air | asphere |
| 3 | 1.88 | 0.684 | 1.5441 / 56.09 | element 2, asphere |
| 4 | -3.397 | 0.02 | air | asphere |
| 5 | 2.229 | 0.235 | 1.65038 / 21.52 | element 3, asphere |
| 6 | 1.345 | 0.406 | air | asphere |
| 7 | -100 | 0.288 | 1.5348 / 55.71 | element 4, asphere |
| 8 | -15.605 | 0.165 | air | asphere |
| 9 | -3.529 | 0.545 | 1.5348 / 55.71 | element 5 |
| 10 | -0.995 | 0.162 | air | asphere |
| 11 | 2.748 | 0.441 | 1.5441 / 56.09 | element 6, asphere |
| 12 | 0.755 | 0.343 | air | asphere |
| 13 | infinity | 0.11 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.6883E-01 | -2.5093E-02 | 1.954894E+00 | -1.1310951E+01 | 3.4871959E+01 | -6.3330397E+01 | 6.8101935E+01 |
| 2 | 0 | -5.3768E-01 | 2.355644E+00 | -9.120138E+00 | 2.4802521E+01 | -4.5327891E+01 | 5.5533425E+01 | -4.4006145E+01 |
| 3 | -6.83477 | -2.77018E-01 | 2.207779E+00 | -9.247739E+00 | 2.4641059E+01 | -4.3721315E+01 | 5.1317366E+01 | -3.8317001E+01 |
| 4 | -60.742668 | 9.4008E-02 | -1.907383E+00 | 7.413528E+00 | -1.8556775E+01 | 3.1300432E+01 | -3.4861801E+01 | 2.4368027E+01 |
| 5 | -4.028693 | 2.727E-02 | -1.438045E+00 | 4.326168E+00 | -8.190988E+00 | 1.204587E+01 | -1.2826537E+01 | 8.720646E+00 |
| 6 | -5.336053 | 6.7509E-02 | -6.9674E-02 | -1.229503E+00 | 5.575564E+00 | -1.1461776E+01 | 1.4282074E+01 | -1.1157295E+01 |
| 7 | 225.406284 | -7.4986E-02 | 4.5053E-02 | 8.3256E-02 | -4.67455E-01 | 6.45852E-01 | -2.647E-01 | 0 |
| 8 | 92.639098 | -9.3236E-02 | -1.02438E-01 | 8.0025E-01 | -2.350296E+00 | 4.021298E+00 | -4.424502E+00 | 3.109982E+00 |
| 10 | -5.87366 | -2.96708E-01 | 5.83599E-01 | -7.43778E-01 | 5.63065E-01 | -1.07014E-01 | -1.55326E-01 | 1.2594E-01 |
| 11 | 0.374685 | -4.39902E-01 | 4.26314E-01 | -3.74229E-01 | 2.41175E-01 | -1.02357E-01 | 2.8256E-02 | -4.959E-03 |
| 12 | -4.326594 | -1.68163E-01 | 1.34445E-01 | -7.9281E-02 | 3.1353E-02 | -8.142E-03 | 1.342E-03 | -1.33E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -4.0204345E+01 | 1.0059709E+01 |
| 2 | 2.0467785E+01 | -4.235641E+00 |
| 3 | 1.6456376E+01 | -3.08567E+00 |
| 4 | -9.658497E+00 | 1.654932E+00 |
| 5 | -3.282724E+00 | 5.13659E-01 |
| 6 | 5.002858E+00 | -9.72556E-01 |
| 8 | -1.225687E+00 | 2.006E-01 |
| 10 | -3.8495E-02 | 4.431E-03 |
| 11 | 5.05E-04 | -2.3E-05 |
| 12 | 7E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.92 | mm | 0.0117 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
