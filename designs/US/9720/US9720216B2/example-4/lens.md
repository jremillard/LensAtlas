# Zoom lens, 18 elements, 16.508 to 53.489 mm, f/2.88

- lens: US9720216B2/example-4
- source: US9720216B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.508 to 53.489
- f_number: 2.88
- half_field_deg: 43.9 to 14.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 18
elements and 6 aspheric surfaces. The focal length is 16.508 to 53.489 mm at f/2.88, with a half
field of 43.9 to 14.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d14 | d25 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 16.508 | 2.88 | 43.9 | 0.8 | 19.778 | 2 | 3.962 |
| 2 | 26.851 | 2.88 | 28 | 8.022 | 7.29 | 5.926 | 7.143 |
| 3 | 53.489 | 2.88 | 14.5 | 24.731 | 0.707 | 7.152 | 16.541 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.44253 | 1.81 | 1.92286 / 18.9 | element 1 |
| 2 | 51.0485 | 5.5 | 1.755 / 52.32 | element 2 |
| 3 | 96.08722 | 0.1 | air |  |
| 4 | 51.06771 | 6.281 | 1.755 / 52.32 | element 3 |
| 5 | 159.70587 | d5 | air |  |
| 6 | 274.86998 | 2 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 13.50517 | 8.25 | air | asphere |
| 8 | -44.35909 | 1.01 | 1.755 / 52.32 | element 5 |
| 9 | 21.39517 | 4.243 | 1.92286 / 18.9 | element 6 |
| 10 | 114.73962 | 0.1 | air |  |
| 11 | 42.34513 | 4.5 | 1.6134 / 44.27 | element 7 |
| 12 | -39.60921 | 1.28 | air |  |
| 13 | -23.13255 | 1 | 1.83481 / 42.72 | element 8 |
| 14 | -56.31648 | d14 | air |  |
| 15 | 27.59432 | 5.48 | 1.68893 / 31.16 | element 9, asphere |
| 16 | -46.86702 | 2 | air | asphere |
| 17 | infinity | 3.6 | air | stop |
| 18 | -4504.29358 | 1.01 | 1.92286 / 18.9 | element 10 |
| 19 | 21.60058 | 6.061 | 1.497 / 81.54 | element 11 |
| 20 | -22.93351 | 1 | air |  |
| 21 | -32.68892 | 3.51 | 1.8061 / 33.27 | element 12 |
| 22 | -15.99815 | 0.8 | 1.6134 / 44.27 | element 13 |
| 23 | 41.96404 | 2.75 | air |  |
| 24 | 20.89777 | 5.401 | 1.63246 / 63.7 | element 14, asphere |
| 25 | -33.31372 | d25 | air | asphere |
| 26 | 203.33391 | 0.8 | 1.6968 / 55.53 | element 15 |
| 27 | 21.29209 | 2.492 | air |  |
| 28 | -308.14973 | 0.81 | 1.8 / 29.84 | element 16 |
| 29 | 66.23081 | 2.2 | 1.497 / 81.54 | element 17 |
| 30 | -143.07733 | d30 | air |  |
| 31 | 283.28159 | 3 | 1.95906 / 17.47 | element 18 |
| 32 | -77.29283 | 19.353 | air |  |
| 33 | infinity | 0.35 | 1.54763 / 54.98 |  |
| 34 | infinity | 0.7 | 1.49784 / 54.98 |  |
| 35 | infinity | 0.517 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | -1.6542763E-05 | 3.1580754E-06 | -1.0841097E-07 | -7.0550768E-09 | 2.3397196E-10 | 1.4614498E-11 | 3.746435E-13 |
| 7 | -0.931799375 | -2.1770307E-05 | 2.0043438E-05 | -4.4632949E-06 | 5.5083629E-07 | -1.94066E-08 | -1.9396074E-09 | 8.0745754E-11 |
| 15 | 0 | 4.0916298E-06 | -6.9760935E-06 | 1.1908851E-06 | -6.1917345E-08 | -1.4260597E-09 | 1.7101476E-10 | -9.4409745E-12 |
| 16 | 0 | 2.3974903E-05 | -5.1303813E-06 | 8.6656166E-07 | -2.3970256E-08 | -4.1181719E-09 | 1.4125246E-10 | 2.2550236E-11 |
| 24 | 0 | -2.6668083E-05 | 4.485358E-07 | -1.8442559E-07 | 3.3004366E-08 | -1.1887222E-09 | -2.3680588E-10 | -5.9327223E-13 |
| 25 | 0 | 2.2688209E-05 | -5.8731599E-06 | 9.5151875E-07 | -2.1896649E-08 | -5.5312058E-09 | -2.149671E-10 | 4.5232924E-11 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 6 | -1.5085872E-14 | -2.4538433E-15 | -8.8199888E-17 | 3.7889786E-18 | 5.6209193E-19 | -1.932898E-20 |
| 7 | 1.0933062E-11 | 1.0514807E-13 | -7.5718025E-14 | -2.6708549E-15 | 5.723064E-16 | -1.6695622E-17 |
| 15 | 2.4503446E-12 | -1.0307497E-13 | 0 | 0 | 0 | 0 |
| 16 | -4.4304671E-13 | -8.9132478E-15 | 0 | 0 | 0 | 0 |
| 24 | 3.1048661E-12 | 1.2826795E-13 | -6.6033389E-15 | -3.3045541E-15 | -4.1085542E-17 | 2.1330614E-17 |
| 25 | 3.0325523E-12 | 8.4353665E-14 | 3.4395677E-15 | -3.8506298E-15 | -4.8917476E-16 | 5.3939655E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.508 | mm | 0.066 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 26.851 | mm | 0.107 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 53.489 | mm | 0.214 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.517 | mm | 0.03 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.517 | mm | 0.03 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.517 | mm | 0.03 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
- The text prints A13 to A16 with two values for three surfaces and does not say which surfaces they
  belong to. They are given here for surfaces 6 and 7, and 24 and 25: with these the rays focus over
  the whole field, with the other choices they do not.
