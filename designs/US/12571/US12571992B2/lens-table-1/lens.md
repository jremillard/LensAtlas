# Camera lens, 9 elements, 7.14 mm

- lens: US12571992B2/lens-table-1
- source: US12571992B2
- example: Lens table 1, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.14
- f_number: 1.95
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 9 elements and 6 aspheric surfaces. The focal length is 7.14 mm.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.754 | 1.026 | 1.544 / 56.1 | element 1, asphere |
| 2 | 9.036 | 0.156 | air | asphere |
| 3 | 11.438 | 0.25 | 1.671 / 19.4 | element 2, asphere |
| 4 | 6.302 | 0.367 | air | asphere |
| 5 | 22.8 | 0.351 | 1.535 / 56.1 | element 3, asphere |
| 6 | 84.507 | 0.236 | air | asphere |
| 7 | -72.785 | 0.3 | 1.671 / 19.4 | element 4, asphere |
| 8 | 70.558 | 0.099 | air | asphere |
| 9 | 14.866 | 0.353 | 1.544 / 56.1 | element 5, asphere |
| 10 | 24.986 | 0.596 | air | asphere |
| 11 | 43.845 | 0.4 | 1.615 / 25.9 | element 6, asphere |
| 12 | 7.103 | 0.116 | air | asphere, conic |
| 13 | 6.293 | 0.45 | 1.535 / 56.1 | element 7, asphere |
| 14 | 8.657 | 0.197 | air | asphere |
| 15 | 3.115 | 0.721 | 1.567 / 38 | element 8, asphere |
| 16 | 17.205 | 1.125 | air | asphere |
| 17 | -21.689 | 0.52 | 1.535 / 56.1 | element 9, asphere |
| 18 | 3.45 | 0.25 | air | asphere |
| 19 | infinity | 0.21 | 1.518 / 64.2 |  |
| 20 | infinity | 0.767 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.9953 | 4.782E-03 | 9.603E-03 | -3.034E-02 | 6.187E-02 | -8.339E-02 | 7.775E-02 | -5.155E-02 |
| 2 | 7.019 | -1.157E-02 | 3.86E-03 | -3.169E-05 | -7.384E-03 | 1.743E-02 | -2.27E-02 | 1.915E-02 |
| 3 | 31.49 | -1.472E-02 | -6.147E-03 | 8.026E-02 | -2.542E-01 | 5.203E-01 | -7.389E-01 | 7.465E-01 |
| 4 | 6.781 | -7.655E-03 | 7.127E-03 | 2.419E-03 | 1.201E-02 | -7.581E-02 | 1.738E-01 | -2.327E-01 |
| 5 | 98.52 | -1.415E-02 | 2.542E-03 | -6.202E-03 | 7.13E-03 | 6.83E-03 | -4.724E-02 | 9.668E-02 |
| 6 | 99 | -1.275E-02 | -1.292E-02 | 6.179E-02 | -1.909E-01 | 3.84E-01 | -5.314E-01 | 5.206E-01 |
| 7 | 99 | -1.582E-02 | 3.352E-02 | -1.146E-01 | 2.527E-01 | -4.059E-01 | 4.867E-01 | -4.399E-01 |
| 8 | -99 | -2.506E-02 | 3.748E-02 | -4.626E-02 | -9.228E-03 | 1.222E-01 | -2.077E-01 | 2.002E-01 |
| 9 | -15.45 | -4.325E-02 | 5.244E-02 | -8.332E-02 | 8.265E-02 | -5.056E-02 | 1.699E-02 | -1.542E-03 |
| 10 | -30.73 | -2.672E-02 | 1.339E-02 | -4.549E-03 | -2.037E-02 | 3.969E-02 | -3.891E-02 | 2.461E-02 |
| 11 | -99 | -5.972E-02 | 5.728E-02 | -4.893E-02 | 2.49E-02 | -9.018E-04 | -9.393E-03 | 7.869E-03 |
| 12 | -1.291 | -1.178E-01 | 1.247E-01 | -1.365E-01 | 1.079E-01 | -5.872E-02 | 2.227E-02 | -6.028E-03 |
| 13 | -1.508 | -6.906E-02 | 8.962E-02 | -1.148E-01 | 9.223E-02 | -4.826E-02 | 1.722E-02 | -4.32E-03 |
| 14 | 0.8828 | -3.949E-02 | 1.943E-02 | -2.39E-02 | 1.831E-02 | -8.525E-03 | 2.618E-03 | -5.569E-04 |
| 15 | -1.005 | -2.123E-02 | 5.064E-04 | -9.635E-04 | 7.837E-04 | -3.538E-04 | 9.434E-05 | -1.574E-05 |
| 16 | 6.256 | 2.803E-02 | -1.125E-02 | 3.362E-03 | -1.057E-03 | 2.763E-04 | -5.306E-05 | 7.353E-06 |
| 17 | 9.184 | -4.888E-02 | 1.096E-02 | -1.394E-03 | 2.91E-04 | -7.102E-05 | 1.118E-05 | -1.117E-06 |
| 18 | -0.8953 | -5.616E-02 | 1.345E-02 | -2.544E-03 | 3.4E-04 | -2.725E-05 | 5.342E-07 | 1.431E-07 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | 2.464E-02 | -8.515E-03 | 2.105E-03 | -3.63E-04 | 4.143E-05 | -2.81E-06 | 8.574E-08 |
| 2 | -1.11E-02 | 4.523E-03 | -1.298E-03 | 2.573E-04 | -3.355E-05 | 2.592E-06 | -8.992E-08 |
| 3 | -5.432E-01 | 2.852E-01 | -1.07E-01 | 2.793E-02 | -4.819E-03 | 4.936E-04 | -2.272E-05 |
| 4 | 2.028E-01 | -1.191E-01 | 4.713E-02 | -1.222E-02 | 1.93E-03 | -1.577E-04 | 4.104E-06 |
| 5 | -1.149E-01 | 8.856E-02 | -4.562E-02 | 1.562E-02 | -3.41E-03 | 4.295E-04 | -2.372E-05 |
| 6 | -3.659E-01 | 1.847E-01 | -6.624E-02 | 1.643E-02 | -2.674E-03 | 2.561E-04 | -1.092E-05 |
| 7 | 2.99E-01 | -1.511E-01 | 5.561E-02 | -1.442E-02 | 2.486E-03 | -2.55E-04 | 1.175E-05 |
| 8 | -1.276E-01 | 5.621E-02 | -1.727E-02 | 3.638E-03 | -5.01E-04 | 4.064E-05 | -1.471E-06 |
| 9 | -6.178E-04 | -1.759E-04 | 3.083E-04 | -1.215E-04 | 2.353E-05 | -2.336E-06 | 9.527E-08 |
| 10 | -1.075E-02 | 3.321E-03 | -7.273E-04 | 1.111E-04 | -1.132E-05 | 6.946E-07 | -1.945E-08 |
| 11 | -3.582E-03 | 1.061E-03 | -2.139E-04 | 2.92E-05 | -2.588E-06 | 1.344E-07 | -3.099E-09 |
| 12 | 1.194E-03 | -1.767E-04 | 1.976E-05 | -1.65E-06 | 9.765E-08 | -3.63E-09 | 6.296E-11 |
| 13 | 7.762E-04 | -1.005E-04 | 9.309E-06 | -6.026E-07 | 2.592E-08 | -6.658E-10 | 7.738E-12 |
| 14 | 8.417E-05 | -9.131E-06 | 7.074E-07 | -3.827E-08 | 1.375E-09 | -2.952E-11 | 2.867E-13 |
| 15 | 1.723E-06 | -1.269E-07 | 6.302E-09 | -2.06E-10 | 4.17E-12 | -4.557E-14 | 1.862E-16 |
| 16 | -7.392E-07 | 5.396E-08 | -2.827E-09 | 1.034E-10 | -2.502E-12 | 3.59E-14 | -2.309E-16 |
| 17 | 7.453E-08 | -3.425E-09 | 1.093E-10 | -2.383E-12 | 3.395E-14 | -2.851E-16 | 1.071E-18 |
| 18 | -1.855E-08 | 1.191E-09 | -4.772E-11 | 1.24E-12 | -2.04E-14 | 1.936E-16 | -8.086E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.14 | mm | 0.0286 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the aspheric terms with four digits. The high ones cancel each other at full
  aperture, so the lost digits blur the image by 10 to 100 um there. At half aperture real rays meet
  well.
