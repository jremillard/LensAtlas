# Miniature camera lens, 8 elements, 7.24 mm

- lens: US12443009B2/table-15
- source: US12443009B2
- example: Table 15, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.24
- half_field_deg: 43.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 8 elements and 16 aspheric surfaces. The focal length is 7.24 mm, with a half field
of 43.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 43.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.588 | 0.808 | 1.544 / 56.0 | element 1, asphere |
| 2 | 6.966 | 0.025 | air | asphere |
| 3 | 5.731 | 0.22 | 1.680 / 18.2 | element 2, asphere |
| 4 | 3.727 | 0.177 | air | asphere |
| 5 | 5.321 | 0.495 | 1.535 / 55.7 | element 3, asphere |
| 6 | 10.608 | 0.275 | air | asphere |
| 7 | 64.629 | 0.263 | 1.567 / 37.4 | element 4, asphere |
| 8 | -172.166 | 0.475 | air | asphere |
| 9 | 48.453 | 0.304 | 1.680 / 18.2 | element 5, asphere |
| 10 | 15.380 | 0.44 | air | asphere |
| 11 | 24.823 | 0.343 | 1.635 / 24.0 | element 6, asphere |
| 12 | 22.754 | 0.595 | air | asphere |
| 13 | 4.765 | 0.555 | 1.567 / 37.4 | element 7, asphere |
| 14 | 11.898 | 1.237 | air | asphere |
| 15 | 10.129 | 0.45 | 1.544 / 56.0 | element 8, asphere |
| 16 | 2.444 | 0.272 | air | asphere |
| 17 | infinity | 0.11 | 1.517 / 64.2 | filter or cover glass |
| 18 | infinity | 0.795 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.405 | 1.033E-02 | -9.338E-03 | 3.46E-02 | -7.979E-02 | 1.2E-01 | -1.237E-01 | 9.01E-02 | -4.708E-02 | 1.772E-02 | -4.757E-03 | 8.883E-04 | -1.095E-04 | 8.008E-06 | -2.627E-07 |
| 2 | 10.71 | 3.152E-02 | -2.107E-01 | 7.022E-01 | -1.535E+00 | 2.315E+00 | -2.483E+00 | 1.932E+00 | -1.1E+00 | 4.585E-01 | -1.381E-01 | 2.928E-02 | -4.141E-03 | 3.505E-04 | -1.343E-05 |
| 3 | -10.03 | 2.769E-02 | -1.693E-01 | 5.827E-01 | -1.292E+00 | 1.98E+00 | -2.166E+00 | 1.721E+00 | -1.002E+00 | 4.271E-01 | -1.316E-01 | 2.855E-02 | -4.132E-03 | 3.579E-04 | -1.403E-05 |
| 4 | -4.131 | 6.383E-03 | -5.834E-02 | 2.525E-01 | -6.345E-01 | 1.079E+00 | -1.301E+00 | 1.14E+00 | -7.347E-01 | 3.487E-01 | -1.206E-01 | 2.958E-02 | -4.877E-03 | 4.845E-04 | -2.19E-05 |
| 5 | 0.046 | -1.273E-02 | 4.066E-02 | -1.314E-01 | 2.8E-01 | -3.443E-01 | 1.969E-01 | 6.994E-02 | -2.322E-01 | 2.121E-01 | -1.123E-01 | 3.782E-02 | -8.01E-03 | 9.773E-04 | -5.258E-05 |
| 6 | -2.522 | -6.531E-03 | 8.877E-03 | -1.151E-01 | 5.649E-01 | -1.572E+00 | 2.861E+00 | -3.593E+00 | 3.194E+00 | -2.027E+00 | 9.121E-01 | -2.843E-01 | 5.836E-02 | -7.094E-03 | 3.866E-04 |
| 7 | -99 | -7.438E-03 | -9.261E-02 | 4.761E-01 | -1.449E+00 | 2.908E+00 | -4.033E+00 | 3.97E+00 | -2.812E+00 | 1.435E+00 | -5.221E-01 | 1.317E-01 | -2.186E-02 | 2.14E-03 | -9.343E-05 |
| 8 | -1.654 | -2.4E-02 | 9.506E-02 | -4.943E-01 | 1.607E+00 | -3.442E+00 | 5.113E+00 | -5.432E+00 | 4.192E+00 | -2.358E+00 | 9.581E-01 | -2.741E-01 | 5.239E-02 | -6.012E-03 | 3.133E-04 |
| 9 | -91.947 | -5.332E-02 | 1.227E-01 | -5.699E-01 | 1.78E+00 | -3.794E+00 | 5.678E+00 | -6.092E+00 | 4.737E+00 | -2.673E+00 | 1.083E+00 | -3.065E-01 | 5.754E-02 | -6.433E-03 | 3.241E-04 |
| 10 | -8.094 | -6.037E-02 | 1.347E-01 | -4.495E-01 | 1.034E+00 | -1.64E+00 | 1.83E+00 | -1.462E+00 | 8.442E-01 | -3.525E-01 | 1.052E-01 | -2.187E-02 | 3.002E-03 | -2.443E-04 | 8.915E-06 |
| 11 | -62.55 | -5.156E-02 | -2.055E-02 | 1.887E-01 | -4.415E-01 | 6.199E-01 | -5.914E-01 | 3.988E-01 | -1.932E-01 | 6.744E-02 | -1.678E-02 | 2.904E-03 | -3.316E-04 | 2.247E-05 | -6.844E-07 |
| 12 | -24.666 | -8.572E-02 | 7.248E-02 | -6.796E-02 | 5.593E-02 | -3.693E-02 | 1.78E-02 | -5.912E-03 | 1.252E-03 | -1.328E-04 | -5.391E-06 | 3.884E-06 | -5.493E-07 | 3.645E-08 | -9.807E-10 |
| 13 | 1.134 | -6.041E-02 | 1.267E-02 | -1.973E-05 | -4.776E-03 | 4.73E-03 | -3.021E-03 | 1.358E-03 | -4.278E-04 | 9.353E-05 | -1.404E-05 | 1.416E-06 | -9.155E-08 | 3.43E-09 | -5.663E-11 |
| 14 | -0.257 | -3.6E-02 | 1.135E-02 | -7.236E-03 | 4.636E-03 | -2.399E-03 | 8.616E-04 | -2.053E-04 | 3.165E-05 | -2.956E-06 | 1.272E-07 | 3.535E-09 | -7.331E-10 | 3.503E-11 | -6.022E-13 |
| 15 | 0 | -1.394E-01 | 6.304E-02 | -2.108E-02 | 5.005E-03 | -8.318E-04 | 9.856E-05 | -8.483E-06 | 5.357E-07 | -2.482E-08 | 8.34E-10 | -1.977E-11 | 3.134E-13 | -2.981E-15 | 1.286E-17 |
| 16 | -7.956 | -8.865E-02 | 4.238E-02 | -1.379E-02 | 3.088E-03 | -4.879E-04 | 5.548E-05 | -4.602E-06 | 2.798E-07 | -1.242E-08 | 3.964E-10 | -8.832E-12 | 1.3E-13 | -1.132E-15 | 4.396E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.24 | mm | 0.029 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent prints the high aspheric terms with few digits. Changing them within their last digit
  moves the rays of the outer field by more than 0.1 mm, so the blur there says nothing about the
  lens.
