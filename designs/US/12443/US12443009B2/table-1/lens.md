# Miniature camera lens, 8 elements, 7.46 mm

- lens: US12443009B2/table-1
- source: US12443009B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.46
- half_field_deg: 42.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 8 elements and 16 aspheric surfaces. The focal length is 7.46 mm, with a half field
of 42.7 degrees.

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
- Half field: 42.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.569 | 0.787 | 1.544 / 56.0 | element 1, asphere |
| 2 | 6.791 | 0.025 | air | asphere |
| 3 | 5.789 | 0.22 | 1.680 / 18.2 | element 2, asphere |
| 4 | 3.772 | 0.167 | air | asphere |
| 5 | 4.858 | 0.562 | 1.535 / 55.7 | element 3, asphere |
| 6 | 9.410 | 0.251 | air | asphere |
| 7 | 19.735 | 0.25 | 1.567 / 37.4 | element 4, asphere |
| 8 | 21.657 | 0.512 | air | asphere |
| 9 | 52.749 | 0.321 | 1.680 / 18.2 | element 5, asphere |
| 10 | 17.204 | 0.487 | air | asphere |
| 11 | 18.041 | 0.34 | 1.635 / 24.0 | element 6, asphere |
| 12 | 20.054 | 0.58 | air | asphere |
| 13 | 4.823 | 0.477 | 1.567 / 37.4 | element 7, asphere |
| 14 | 9.955 | 1.202 | air | asphere |
| 15 | 10.211 | 0.477 | 1.544 / 56.0 | element 8, asphere |
| 16 | 2.285 | 0.302 | air | asphere |
| 17 | infinity | 0.11 | 1.517 / 64.2 | filter or cover glass |
| 18 | infinity | 0.77 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.385 | 5.851E-02 | -4.243E-01 | 1.643E+00 | -3.72E+00 | 5.475E+00 | -5.538E+00 | 3.976E+00 | -2.058E+00 | 7.709E-01 | -2.071E-01 | 3.888E-02 | -4.844E-03 | 3.598E-04 | -1.205E-05 |
| 2 | 10.59 | 6.883E-02 | -5.432E-01 | 1.898E+00 | -3.851E+00 | 5.052E+00 | -4.56E+00 | 2.935E+00 | -1.371E+00 | 4.676E-01 | -1.155E-01 | 2.015E-02 | -2.363E-03 | 1.677E-04 | -5.468E-06 |
| 3 | -10.876 | 2.584E-02 | -1.737E-01 | 5.327E-01 | -8.263E-01 | 6.181E-01 | -2.351E-02 | -3.984E-01 | 4.106E-01 | -2.266E-01 | 7.958E-02 | -1.833E-02 | 2.692E-03 | -2.294E-04 | 8.647E-06 |
| 4 | -4.272 | 1.172E-02 | 7.702E-02 | -6.617E-01 | 2.233E+00 | -4.462E+00 | 5.896E+00 | -5.41E+00 | 3.531E+00 | -1.652E+00 | 5.503E-01 | -1.275E-01 | 1.952E-02 | -1.775E-03 | 7.263E-05 |
| 5 | 0.417 | -2.28E-02 | 2.323E-01 | -1.154E+00 | 3.293E+00 | -6.055E+00 | 7.634E+00 | -6.818E+00 | 4.387E+00 | -2.041E+00 | 6.806E-01 | -1.585E-01 | 2.448E-02 | -2.252E-03 | 9.335E-05 |
| 6 | -8.163 | -2.888E-02 | 1.083E-01 | -3.26E-01 | 6.649E-01 | -9.328E-01 | 9.292E-01 | -6.622E-01 | 3.327E-01 | -1.116E-01 | 2.091E-02 | -1.73E-04 | -9.184E-04 | 1.998E-04 | -1.461E-05 |
| 7 | -57.077 | -1.086E-02 | -7.23E-02 | 3.43E-01 | -1.036E+00 | 2.18E+00 | -3.24E+00 | 3.46E+00 | -2.682E+00 | 1.51E+00 | -6.119E-01 | 1.737E-01 | -3.281E-02 | 3.7E-03 | -1.884E-04 |
| 8 | -51.784 | -2.414E-02 | -1.928E-01 | 1.77E+00 | -7.188E+00 | 1.752E+01 | -2.821E+01 | 3.148E+01 | -2.491E+01 | 1.408E+01 | -5.65E+00 | 1.57E+00 | -2.873E-01 | 3.107E-02 | -1.504E-03 |
| 9 | 99 | -8.324E-02 | 5.047E-01 | -2.75E+00 | 9.016E+00 | -1.939E+01 | 2.88E+01 | -3.04E+01 | 2.315E+01 | -1.277E+01 | 5.05E+00 | -1.396E+00 | 2.562E-01 | -2.804E-02 | 1.385E-03 |
| 10 | -16.07 | -7.458E-02 | 2.371E-01 | -8.973E-01 | 2.213E+00 | -3.671E+00 | 4.237E+00 | -3.478E+00 | 2.055E+00 | -8.751E-01 | 2.658E-01 | -5.608E-02 | 7.805E-03 | -6.434E-04 | 2.377E-05 |
| 11 | -99 | -6.552E-02 | 1.11E-01 | -2.847E-01 | 5.482E-01 | -7.581E-01 | 7.525E-01 | -5.394E-01 | 2.798E-01 | -1.047E-01 | 2.786E-02 | -5.131E-03 | 6.201E-04 | -4.415E-05 | 1.401E-06 |
| 12 | -27.356 | -7.397E-02 | 5.267E-02 | -2.526E-02 | -2.997E-02 | 7.328E-02 | -7.312E-02 | 4.478E-02 | -1.846E-02 | 5.285E-03 | -1.054E-03 | 1.436E-04 | -1.276E-05 | 6.656E-07 | -1.546E-08 |
| 13 | 1.18 | -6.641E-02 | 1.657E-02 | 1.451E-02 | -4.215E-02 | 4.336E-02 | -2.656E-02 | 1.084E-02 | -3.072E-03 | 6.125E-04 | -8.557E-05 | 8.188E-06 | -5.106E-07 | 1.869E-08 | -3.043E-10 |
| 14 | -1.687 | -3.768E-02 | 1.836E-03 | 1.443E-02 | -2.062E-02 | 1.482E-02 | -6.73E-03 | 2.088E-03 | -4.572E-04 | 7.134E-05 | -7.876E-06 | 5.999E-07 | -2.995E-08 | 8.811E-10 | -1.156E-11 |
| 15 | 0.203 | -1.6E-01 | 7.913E-02 | -2.862E-02 | 7.391E-03 | -1.343E-03 | 1.739E-04 | -1.631E-05 | 1.117E-06 | -5.586E-08 | 2.016E-09 | -5.111E-11 | 8.631E-13 | -8.717E-15 | 3.982E-17 |
| 16 | -13.875 | -6.932E-02 | 2.77E-02 | -7.877E-03 | 1.611E-03 | -2.376E-04 | 2.524E-05 | -1.919E-06 | 1.022E-07 | -3.629E-09 | 7.485E-11 | -3.939E-13 | -2.003E-14 | 4.816E-16 | -3.499E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.46 | mm | 0.0298 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
