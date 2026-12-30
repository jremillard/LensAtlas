# Zoom lens, 18 elements, 27.27 to 158.14 mm, f/3.5 to 5.71

- lens: US12468132B2/example-8
- source: US12468132B2
- example: Example 8, TABLE-US-00022 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 27.27 to 158.14
- f_number: 3.5 to 5.71
- half_field_deg: 40.1 to 7.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 18
elements and 8 aspheric surfaces. The focal length is 27.27 to 158.14 mm at f/3.5 to 5.71, with a
half field of 40.1 to 7.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d22 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 27.27 | 3.5 | 40.1 | 0.9973 | 17.9529 | 5.3857 | 16.2223 |
| 2 | 65.82 | 4.09 | 18 | 21.3287 | 7.4497 | 2.2104 | 42.3725 |
| 3 | 158.14 | 5.71 | 7.7 | 49.8494 | 1.4898 | 0.9966 | 68.8554 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 128.9392 | 1.4289 | 1.84666 / 23.78 | element 1 |
| 2 | 75.8357 | 3.729 | 1.52841 / 76.45 | element 2 |
| 3 | 579.7203 | 0.1002 | air |  |
| 4 | 70.4460 | 3.0496 | 1.63995 / 54.13 | element 3 |
| 5 | 268.1538 | d5 | air |  |
| 6 | -91.6351 | 1.4882 | 1.88202 / 37.22 | element 4, asphere |
| 7 | 39.7641 | 6.3984 | air | asphere |
| 8 | -35.5668 | 0.9711 | 1.65480 / 61.24 | element 5 |
| 9 | 29.2320 | 4.2153 | 1.84666 / 23.78 | element 6 |
| 10 | -67.5262 | 5.5435 | air |  |
| 11 | -20.7318 | 0.8791 | 1.77224 / 53.14 | element 7 |
| 12 | -39.0867 | d12 | air |  |
| 13 | infinity | 1.4998 | air | stop |
| 14 | 30.9632 | 3.721 | 1.78487 / 47.90 | element 8, asphere |
| 15 | 394.8815 | 0.1002 | air | asphere |
| 16 | 27.3611 | 4.4143 | 1.57260 / 71.49 | element 9 |
| 17 | 82.2648 | 0.1145 | air |  |
| 18 | 32.6139 | 1.0024 | 1.98420 / 28.25 | element 10 |
| 19 | 14.7907 | 6.7826 | 1.49000 / 56.88 | element 11 |
| 20 | -81939.3504 | 1.6201 | air |  |
| 21 | -41.7290 | 0.8581 | 1.83069 / 46.29 | element 12 |
| 22 | 92.2691 | d22 | air |  |
| 23 | 33.3917 | 6.6373 | 1.50349 / 81.90 | element 13 |
| 24 | -31.5654 | 0.8837 | 1.94697 / 33.90 | element 14 |
| 25 | -91.9956 | 0.0998 | air |  |
| 26 | 52.2276 | 6.5463 | 1.77614 / 52.73 | element 15, asphere |
| 27 | -33.6763 | 1.306 | air | asphere |
| 28 | 57.6224 | 4.1762 | 1.98956 / 21.84 | element 16 |
| 29 | -94.2052 | 0.9518 | 1.93352 / 36.23 | element 17 |
| 30 | 21.6482 | 15.6002 | air |  |
| 31 | -48.3506 | 3.3645 | 1.51633 / 64.06 | element 18, asphere |
| 32 | -113.3578 | d32 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 2.0645694E-04 | 1.1133536E-05 | -9.8551481E-06 | 1.8325493E-06 | -2.0648927E-07 | 1.1961611E-08 | 4.3585542E-10 | -1.2564221E-10 | 5.844366E-12 | 3.1440881E-13 | -4.4337613E-14 | 1.7823159E-15 | -2.5683728E-17 |
| 7 | 0 | 2.1722228E-04 | 5.6892667E-06 | -6.6432828E-06 | 1.0830564E-06 | -1.4376382E-07 | 1.9373033E-08 | -2.0779092E-09 | 1.6102768E-10 | -9.7109616E-12 | 5.0888495E-13 | -2.326942E-14 | 7.908589E-16 | -1.3702066E-17 |
| 14 | 0 | 2.7383011E-06 | -1.2003285E-07 | -7.1613485E-08 | 4.7866771E-08 | -1.2040299E-08 | 1.6182252E-09 | -1.2831347E-10 | 1.1047386E-11 | -1.7460898E-12 | 2.0553776E-13 | -1.3002413E-14 | 4.0488604E-16 | -4.7635459E-18 |
| 15 | 0 | 8.4498736E-06 | -1.8903756E-06 | 5.3922288E-07 | -7.2789796E-08 | 2.2084039E-09 | 5.1984767E-10 | -3.6871169E-11 | -2.3769924E-12 | 1.5823043E-13 | 1.7117526E-14 | -1.0079318E-15 | -3.3778985E-17 | 2.1742752E-18 |
| 26 | 0 | -1.6316232E-05 | -2.0392103E-06 | 5.0573049E-07 | -6.9662086E-08 | 4.6335441E-09 | 1.5102016E-10 | -6.0614961E-11 | 4.3123332E-12 | -8.7270345E-14 | 1.2402659E-14 | -2.4979974E-15 | 1.5882642E-16 | -3.3947965E-18 |
| 27 | 0 | 9.7614767E-06 | -1.9028949E-06 | 4.372509E-07 | -8.1361261E-08 | 1.1136256E-08 | -8.8152244E-10 | 1.2445456E-11 | 2.6252836E-12 | -2.9628136E-14 | -1.4494018E-14 | 5.2279038E-16 | 1.8187197E-17 | -9.0637881E-19 |
| 31 | 0 | -4.7682149E-05 | -1.6469488E-06 | -2.5485254E-07 | 2.3501599E-07 | -4.3985894E-08 | 3.0183602E-09 | 3.4043528E-11 | -1.3817648E-11 | 3.0201114E-13 | 3.7899487E-14 | -4.0606498E-15 | 2.5042581E-16 | -6.8852908E-18 |
| 32 | 0 | -4.6378152E-05 | -3.9449178E-06 | 9.1921917E-07 | -5.8313375E-08 | -4.0193222E-09 | 6.2062123E-10 | -1.7443976E-12 | -1.6220335E-12 | -1.1558761E-13 | 1.3593337E-14 | 6.1724864E-18 | -2.6266586E-17 | 5.3414769E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 27.27 | mm | 0.109 | printed | TABLE-US-00022 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.2223 | mm | 0.0136 | printed | TABLE-US-00022 or the text next to it |
| f_2 | focal length | position 2 | 65.82 | mm | 0.263 | printed | TABLE-US-00022 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 42.3725 | mm | 0.0329 | printed | TABLE-US-00022 or the text next to it |
| f_3 | focal length | position 3 | 158.14 | mm | 0.633 | printed | TABLE-US-00022 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 68.8554 | mm | 0.0791 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
- The printed angle is the full field; half of it is given here.
