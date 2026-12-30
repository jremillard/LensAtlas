# Miniature camera lens, 7 elements, 6 mm, f/1.85

- lens: US11635587B2/example-3
- source: US11635587B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- f_number: 1.85
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens including
seven lenses of +--+0+, +--+-+-, +---+- or +--++- refractive powers". It has 7 elements and 14
aspheric surfaces. The focal length is 6 mm at f/1.85, with a half field of 42.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.85 (focal length divided by entrance pupil diameter).
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.7649 | air | stop |
| 2 | 2.0741 | 0.9053 | 1.544 / 55.86 | element 1, asphere |
| 3 | 6.8380 | 0.0844 | air | asphere |
| 4 | 9.4830 | 0.3 | 1.671 / 19.24 | element 2, asphere |
| 5 | 4.8541 | 0.4558 | air | asphere |
| 6 | 13.6257 | 0.3068 | 1.671 / 19.24 | element 3, asphere |
| 7 | 12.4150 | 0.2978 | air | asphere |
| 8 | -24.4084 | 0.4689 | 1.544 / 55.86 | element 4, asphere |
| 9 | -6.5781 | 0.2079 | air | asphere |
| 10 | -9.0141 | 0.3994 | 1.671 / 19.24 | element 5, asphere |
| 11 | -15.9057 | 0.4746 | air | asphere |
| 12 | 4.9797 | 0.5056 | 1.535 / 55.66 | element 6, asphere |
| 13 | 81.5273 | 0.6542 | air | asphere |
| 14 | -63.8017 | 0.65 | 1.535 / 55.66 | element 7, asphere |
| 15 | 2.3801 | 0.7677 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 17 | infinity | 0.1179 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -9.150742E-03 | 4.049141E-02 | -8.731692E-02 | 1.192862E-01 | -1.040792E-01 | 5.808425E-02 | -2.004009E-02 | 3.892169E-03 | -3.259019E-04 |
| 3 | 0 | -1.935426E-02 | -3.348826E-02 | 1.318769E-01 | -2.092355E-01 | 1.984865E-01 | -1.177012E-01 | 4.264877E-02 | -8.614908E-03 | 7.392554E-04 |
| 4 | 0 | -3.018013E-02 | 9.220281E-03 | 7.337861E-02 | -1.491288E-01 | 1.60602E-01 | -1.052038E-01 | 4.174606E-02 | -9.16273E-03 | 8.481002E-04 |
| 5 | 0 | -3.811334E-03 | 1.603758E-02 | 4.989992E-02 | -1.432832E-01 | 2.094367E-01 | -1.82891E-01 | 9.672251E-02 | -2.853416E-02 | 3.676668E-03 |
| 6 | 0 | -2.80041E-02 | -7.657328E-02 | 1.902288E-01 | -2.87785E-01 | 2.661115E-01 | -1.505095E-01 | 4.902664E-02 | -7.694755E-03 | 3.344298E-04 |
| 7 | 0 | -3.014295E-02 | -2.134739E-02 | 4.407642E-03 | 4.942049E-02 | -9.330147E-02 | 8.215917E-02 | -3.958092E-02 | 1.013245E-02 | -1.077323E-03 |
| 8 | 0 | 3.019231E-02 | -1.129202E-01 | 1.451732E-01 | -1.194406E-01 | 6.421202E-02 | -2.156607E-02 | 4.329875E-03 | -4.751641E-04 | 2.193501E-05 |
| 9 | 0 | 9.814787E-02 | -2.08276E-01 | 1.952191E-01 | -1.160455E-01 | 4.644636E-02 | -1.204952E-02 | 1.912398E-03 | -1.678893E-04 | 6.235382E-06 |
| 10 | 0 | 1.094561E-01 | -2.074618E-01 | 1.670775E-01 | -7.935525E-02 | 2.433211E-02 | -4.86936E-03 | 6.138619E-04 | -4.420186E-05 | 1.383962E-06 |
| 11 | 16.4 | 4.632825E-02 | -1.081383E-01 | 8.222513E-02 | -3.45505E-02 | 9.083893E-03 | -1.526586E-03 | 1.590424E-04 | -9.346665E-06 | 2.366816E-07 |
| 12 | 0 | 3.111593E-02 | -4.16242E-02 | 1.842882E-02 | -5.897741E-03 | 1.293129E-03 | -1.836771E-04 | 1.612198E-05 | -7.939241E-07 | 1.675304E-08 |
| 13 | 0 | 4.323965E-02 | -1.784015E-02 | 2.744398E-03 | -1.532936E-04 | -2.159023E-05 | 5.691686E-06 | -5.73872E-07 | 2.849376E-08 | -5.622106E-10 |
| 14 | 0 | -1.091282E-01 | 4.740471E-02 | -1.148147E-02 | 1.744305E-03 | -1.734799E-04 | 1.139949E-05 | -4.794964E-07 | 1.170801E-08 | -1.259539E-10 |
| 15 | -10.9 | -4.66282E-02 | 1.334122E-02 | -2.163037E-03 | 1.369883E-04 | 9.628293E-06 | -2.40553E-06 | 1.797055E-07 | -6.201218E-09 | 8.34587E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.024 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 13, 14, 15, 18, 19.
