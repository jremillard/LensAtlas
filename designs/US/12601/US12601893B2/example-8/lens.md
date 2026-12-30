# Camera lens, 8 elements, 4.85 mm

- lens: US12601893B2/example-8
- source: US12601893B2
- example: Example 8, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.85
- f_number: not given
- half_field_deg: 45.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 8 elements and 16 aspheric surfaces. The focal length is 4.85 mm, with a half field of 45.6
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
- Half field: 45.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.179 | 0.71 | 1.544 / 56 | element 1, asphere |
| 2 | 7.069 | 0.116 | air | asphere |
| 3 | 9.893 | 0.21 | 1.68 / 18.2 | element 2, asphere |
| 4 | 4.879 | 0.164 | air | asphere |
| 5 | 7.977 | 0.353 | 1.535 / 55.7 | element 3, asphere |
| 6 | -62.034 | 0.362 | air | asphere |
| 7 | -15.622 | 0.269 | 1.635 / 24 | element 4, asphere |
| 8 | -27.636 | 0.341 | air | asphere |
| 9 | 7.932 | 0.271 | 1.567 / 37.4 | element 5, asphere |
| 10 | 5.116 | 0.316 | air | asphere |
| 11 | 6.57 | 0.465 | 1.544 / 56 | element 6, asphere |
| 12 | -4.683 | 0.385 | air | asphere |
| 13 | -5.047 | 0.34 | 1.671 / 19.2 | element 7, asphere |
| 14 | -4.761 | 0.429 | air | asphere |
| 15 | 15.082 | 0.409 | 1.535 / 55.7 | element 8, asphere |
| 16 | 1.678 | 0.25 | air | asphere |
| 17 | infinity | 0.11 | 1.517 / 64.2 |  |
| 18 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.216 | 2.356E-02 | -1.593E-02 | 8.413E-02 | -3.255E-01 | 8.226E-01 | -1.444E+00 | 1.799E+00 |
| 2 | -39.745 | -3.438E-02 | 2.755E-01 | -1.679E+00 | 6.487E+00 | -1.699E+01 | 3.13E+01 | -4.152E+01 |
| 3 | 28.141 | -5.14E-02 | 3.41E-01 | -2.229E+00 | 9.881E+00 | -2.931E+01 | 6.015E+01 | -8.728E+01 |
| 4 | 12.469 | 1.307E-02 | -5.666E-01 | 5.809E+00 | -3.761E+01 | 1.668E+02 | -5.217E+02 | 1.169E+03 |
| 5 | 13.913 | -3.161E-03 | -2.331E-01 | 2.569E+00 | -1.701E+01 | 7.381E+01 | -2.197E+02 | 4.615E+02 |
| 6 | 99 | -1.869E-02 | 2.48E-02 | -2.452E-01 | 1.812E+00 | -9.39E+00 | 3.26E+01 | -7.702E+01 |
| 7 | -61.266 | -7.069E-02 | 5.311E-02 | -2.851E-01 | 9.565E-01 | -2.347E+00 | 3.482E+00 | -1.538E+00 |
| 8 | -89.578 | -7.082E-02 | 3.409E-02 | 3.056E-02 | -3.842E-01 | 1.071E+00 | -1.744E+00 | 1.822E+00 |
| 9 | -42.121 | -1.614E-01 | 1.692E-01 | -3.296E-01 | 8.983E-01 | -1.966E+00 | 2.971E+00 | -3.107E+00 |
| 10 | 1.382 | -1.994E-01 | 1.503E-01 | -2.299E-01 | 4.534E-01 | -7.633E-01 | 9.489E-01 | -8.457E-01 |
| 11 | 5.345 | -1.484E-02 | 4.356E-02 | -1.322E-01 | 2.09E-01 | -2.521E-01 | 2.255E-01 | -1.435E-01 |
| 12 | -5.74 | 4.741E-02 | 6.367E-02 | -1.088E-01 | 7.068E-02 | -3.113E-02 | 1.647E-02 | -1.057E-02 |
| 13 | -0.998 | 3.77E-02 | 7.763E-02 | -1.589E-01 | 1.415E-01 | -8.236E-02 | 3.57E-02 | -1.226E-02 |
| 14 | -6.128 | 5.046E-02 | 3.167E-02 | -8.274E-02 | 6.344E-02 | -2.672E-02 | 6.644E-03 | -8.827E-04 |
| 15 | -37.598 | -1.226E-01 | 5.67E-02 | -2.829E-02 | 1.193E-02 | -3.443E-03 | 6.754E-04 | -9.277E-05 |
| 16 | -5.64 | -6.731E-02 | 2.899E-02 | -1.076E-02 | 3.514E-03 | -9.637E-04 | 2.034E-04 | -3.146E-05 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | -1.61E+00 | 1.035E+00 | -4.73E-01 | 1.496E-01 | -3.112E-02 | 3.823E-03 | -2.101E-04 |
| 2 | 4.005E+01 | -2.81E+01 | 1.417E+01 | -5.002E+00 | 1.171E+00 | -1.634E-01 | 1.027E-02 |
| 3 | 9.032E+01 | -6.637E+01 | 3.393E+01 | -1.155E+01 | 2.399E+00 | -2.485E-01 | 6.176E-03 |
| 4 | -1.893E+03 | 2.214E+03 | -1.85E+03 | 1.075E+03 | -4.128E+02 | 9.402E+01 | -9.618E+00 |
| 5 | -6.943E+02 | 7.51E+02 | -5.787E+02 | 3.098E+02 | -1.094E+02 | 2.293E+01 | -2.157E+00 |
| 6 | 1.265E+02 | -1.462E+02 | 1.185E+02 | -6.605E+01 | 2.41E+01 | -5.189E+00 | 4.997E-01 |
| 7 | -5.082E+00 | 1.254E+01 | -1.452E+01 | 1.012E+01 | -4.325E+00 | 1.05E+00 | -1.112E-01 |
| 8 | -1.178E+00 | 3.483E-01 | 1.134E-01 | -1.666E-01 | 7.689E-02 | -1.762E-02 | 1.68E-03 |
| 9 | 2.273E+00 | -1.164E+00 | 4.116E-01 | -9.665E-02 | 1.394E-02 | -1.042E-03 | 2.43E-05 |
| 10 | 5.385E-01 | -2.449E-01 | 7.899E-02 | -1.766E-02 | 2.605E-03 | -2.281E-04 | 8.991E-06 |
| 11 | 6.419E-02 | -2.013E-02 | 4.393E-03 | -6.533E-04 | 6.308E-05 | -3.563E-06 | 8.932E-08 |
| 12 | 5.222E-03 | -1.725E-03 | 3.784E-04 | -5.475E-05 | 5.04E-06 | -2.682E-07 | 6.29E-09 |
| 13 | 3.337E-03 | -6.949E-04 | 1.059E-04 | -1.128E-05 | 7.895E-07 | -3.25E-08 | 5.954E-10 |
| 14 | 1.189E-05 | 1.804E-05 | -3.546E-06 | 3.559E-07 | -2.104E-08 | 6.984E-10 | -1.012E-11 |
| 15 | 9.123E-06 | -6.481E-07 | 3.309E-08 | -1.188E-09 | 2.852E-11 | -4.121E-13 | 2.715E-15 |
| 16 | 3.505E-06 | -2.796E-07 | 1.58E-08 | -6.172E-10 | 1.584E-11 | -2.401E-13 | 1.629E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.85 | mm | 0.0194 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Half of the picture diagonal: 5.107 mm.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms go up to A30 and are printed with four digits. This is too coarse for the rim:
  rays more than about 0.7 mm from the axis do not meet sharply.
- **Sign corrected:** the patent prints A4 of surface 8 as 7.082E-02. With the minus sign the
  picture near the axis is sharp to 2 micrometres instead of 70.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
