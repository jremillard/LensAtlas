# Camera lens, 8 elements, 4.53 mm

- lens: US12601893B2/example-2
- source: US12601893B2
- example: Example 2, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.53
- f_number: not given
- half_field_deg: 47
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 8 elements and 16 aspheric surfaces. The focal length is 4.53 mm, with a half field of 47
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
- Half field: 47 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.998 | 0.631 | 1.544 / 56 | element 1, asphere |
| 2 | 6.204 | 0.093 | air | asphere |
| 3 | 10.74 | 0.21 | 1.68 / 18.2 | element 2, asphere |
| 4 | 5.113 | 0.116 | air | asphere |
| 5 | 6.315 | 0.342 | 1.535 / 55.7 | element 3, asphere |
| 6 | 225.509 | 0.313 | air | asphere |
| 7 | 70.236 | 0.212 | 1.68 / 18.2 | element 4, asphere |
| 8 | 34.089 | 0.161 | air | asphere |
| 9 | -4.693 | 0.275 | 1.535 / 55.7 | element 5, asphere |
| 10 | -4.22 | 0.199 | air | asphere |
| 11 | 7.304 | 0.28 | 1.614 / 25.9 | element 6, asphere |
| 12 | 3.448 | 0.193 | air | asphere |
| 13 | 6.346 | 0.46 | 1.567 / 37.4 | element 7, asphere |
| 14 | -2.968 | 0.555 | air | asphere |
| 15 | 21.615 | 0.4 | 1.535 / 55.7 | element 8, asphere |
| 16 | 1.506 | 0.2 | air | asphere |
| 17 | infinity | 0.11 | 1.517 / 64.2 |  |
| 18 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.556 | 1.232E-02 | 1.787E-01 | -1.081E+00 | 4.078E+00 | -1.044E+01 | 1.873E+01 | -2.405E+01 |
| 2 | -57.999 | -3.438E-02 | 2.984E-01 | -2.12E+00 | 9.286E+00 | -2.744E+01 | 5.716E+01 | -8.594E+01 |
| 3 | 33.623 | -6.107E-02 | 4.082E-01 | -3.043E+00 | 1.495E+01 | -4.722E+01 | 1E+02 | -1.456E+02 |
| 4 | 12.629 | -4.693E-02 | 6.437E-01 | -7.86E+00 | 5.639E+01 | -2.564E+02 | 7.899E+02 | -1.714E+03 |
| 5 | 3.44 | -1.455E-02 | -1.108E-02 | -1.981E-02 | 2.569E+00 | -2.546E+01 | 1.296E+02 | -4.103E+02 |
| 6 | 99 | -1.715E-02 | -8.236E-03 | -4.037E-01 | 6.116E+00 | -4.208E+01 | 1.722E+02 | -4.624E+02 |
| 7 | 99 | -1.065E-01 | 1.062E-01 | 2.34E-01 | -8.022E+00 | 5.274E+01 | -1.971E+02 | 4.879E+02 |
| 8 | 99 | -4.761E-02 | -3.962E-01 | 3.935E+00 | -2.287E+01 | 8.35E+01 | -2.061E+02 | 3.578E+02 |
| 9 | 3.95 | 3.432E-02 | -2.858E-01 | 2.649E+00 | -1.411E+01 | 4.56E+01 | -9.792E+01 | 1.469E+02 |
| 10 | 0.112 | -2.548E-02 | 2.014E-01 | -4.613E-01 | -3.838E-01 | 3.643E+00 | -8.298E+00 | 1.101E+01 |
| 11 | -5.046 | -1.497E-01 | 2.275E-01 | -3.127E-02 | -1.369E+00 | 4.249E+00 | -7.138E+00 | 7.858E+00 |
| 12 | -2.003 | -1.623E-01 | 9.196E-02 | -1.19E-03 | -1.877E-01 | 3.737E-01 | -4.282E-01 | 3.324E-01 |
| 13 | 5.209 | 1.034E-01 | -3.329E-01 | 6.086E-01 | -8.442E-01 | 8.87E-01 | -7.047E-01 | 4.169E-01 |
| 14 | -16.889 | 9.481E-02 | -1.037E-01 | 6.635E-02 | 2.632E-02 | -8.976E-02 | 8.127E-02 | -4.273E-02 |
| 15 | 3.161 | -1.839E-01 | 3.701E-02 | 4.151E-02 | -4.34E-02 | 2.19E-02 | -7.025E-03 | 1.537E-03 |
| 16 | -5.946 | -1.123E-01 | 4.659E-02 | -3.32E-03 | -8.201E-03 | 5.389E-03 | -1.854E-03 | 4.128E-04 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | 2.236E+01 | -1.506E+01 | 7.271E+00 | -2.451E+00 | 5.47E-01 | -7.263E-02 | 4.34E-03 |
| 2 | 9.423E+01 | -7.532E+01 | 4.336E+01 | -1.749E+01 | 4.686E+00 | -7.486E-01 | 5.393E-02 |
| 3 | 1.464E+02 | -9.974E+01 | 4.345E+01 | -1.012E+01 | 2.012E-01 | 4.649E-01 | -7.723E-02 |
| 4 | 2.673E+03 | -3.011E+03 | 2.431E+03 | -1.371E+03 | 5.134E+02 | -1.146E+02 | 1.154E+01 |
| 5 | 8.663E+02 | -1.256E+03 | 1.257E+03 | -8.536E+02 | 3.761E+02 | -9.697E+01 | 1.111E+01 |
| 6 | 8.528E+02 | -1.101E+03 | 9.949E+02 | -6.167E+02 | 2.498E+02 | -5.956E+01 | 6.337E+00 |
| 7 | -8.45E+02 | 1.043E+03 | -9.164E+02 | 5.598E+02 | -2.261E+02 | 5.432E+01 | -5.876E+00 |
| 8 | -4.457E+02 | 4.004E+02 | -2.573E+02 | 1.153E+02 | -3.419E+01 | 6.021E+00 | -4.763E-01 |
| 9 | -1.581E+02 | 1.229E+02 | -6.86E+01 | 2.683E+01 | -6.978E+00 | 1.084E+00 | -7.606E-02 |
| 10 | -9.737E+00 | 5.995E+00 | -2.591E+00 | 7.729E-01 | -1.518E-01 | 1.768E-02 | -9.234E-04 |
| 11 | -5.999E+00 | 3.235E+00 | -1.228E+00 | 3.207E-01 | -5.481E-02 | 5.511E-03 | -2.468E-04 |
| 12 | -1.815E-01 | 7.012E-02 | -1.897E-02 | 3.501E-03 | -4.191E-04 | 2.929E-05 | -9.064E-07 |
| 13 | -1.812E-01 | 5.7E-02 | -1.275E-02 | 1.971E-03 | -1.994E-04 | 1.188E-05 | -3.153E-07 |
| 14 | 1.486E-02 | -3.567E-03 | 5.947E-04 | -6.773E-05 | 5.028E-06 | -2.193E-07 | 4.251E-09 |
| 15 | -2.364E-04 | 2.586E-05 | -2.002E-06 | 1.074E-07 | -3.801E-09 | 7.982E-11 | -7.536E-13 |
| 16 | -6.303E-05 | 6.726E-06 | -5.006E-07 | 2.542E-08 | -8.384E-10 | 1.615E-11 | -1.375E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.53 | mm | 0.0181 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Half of the picture diagonal: 5.107 mm.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms go up to A30 and are printed with four digits. This is too coarse for the rim:
  rays more than about 0.7 mm from the axis do not meet sharply.
- **Signs corrected:** surface 2: A4 is printed as 3.438E-02, surface 13: A10 as 8.442E-01, surface
  15: A18 as 2.364E-04, surface 16: A16 as -4.128E-04 and A18 as 6.303E-05. The opposite signs are
  used here. Only they give smooth surfaces, and rays then meet within a few micrometres.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
