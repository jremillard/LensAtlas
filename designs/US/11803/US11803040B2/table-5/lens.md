# Miniature camera lens, 9 elements, 5.257 mm, f/1.9

- lens: US11803040B2/table-5
- source: US11803040B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.257
- f_number: 1.9
- half_field_deg: 40.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd. from the patent "Camera optical
lens". It has 9 elements and 18 aspheric surfaces. The focal length is 5.257 mm at f/1.9, with a
half field of 40.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.556 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 1.029 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.305 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.029 | air | printed place of the stop |
| 2 | 12.274 | 0.473 | 1.64 / 23.54 | 1 in the patent, element 1, asphere |
| 3 | 6.056 | 0.255 | air | 2 in the patent, asphere |
| 4 | 2.51 | 0.755 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | 203.999 | 0.108 | air | 4 in the patent, asphere |
| 6 | 2.821 | 0.275 | 1.64 / 23.54 | 5 in the patent, element 3, asphere |
| 7 | 2.205 | 0.409 | air | 6 in the patent, asphere |
| 8 | 6.498 | 0.39 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -18.734 | 0.083 | air | 8 in the patent, asphere |
| 10 | -8.15 | 0.221 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | 10.744 | 0.202 | air | 10 in the patent, asphere |
| 12 | 12.03 | 0.657 | 1.5444 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | -11.035 | 0.055 | air | 12 in the patent, asphere |
| 14 | -6.117 | 0.22 | 1.64 / 23.54 | 13 in the patent, element 7, asphere |
| 15 | -16.198 | 0.174 | air | 14 in the patent, asphere |
| 16 | 2.489 | 0.61 | 1.5444 / 55.82 | 15 in the patent, element 8, asphere |
| 17 | 4.477 | 0.743 | air | 16 in the patent, asphere |
| 18 | 13.846 | 0.893 | 1.5308 / 55.79 | 17 in the patent, element 9, asphere |
| 19 | 2.354 | 0.484 | air | 18 in the patent, asphere |
| 20 | infinity | 0.21 | 1.5168 / 64.17 | 19 in the patent |
| 21 | infinity | 0.204 | air | 20 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -26.983 | -5.9334E-03 | -3.9696E-03 | 5.928E-03 | -3.0032E-03 | 8.3789E-04 | -1.3106E-04 | 9.1774E-06 |
| 3 | -21.35 | -8.6207E-03 | -5.6603E-03 | 1.3252E-02 | -8.0266E-03 | 2.6395E-03 | -4.9453E-04 | 4.3692E-05 |
| 4 | -0.57408 | -1.2084E-02 | 2.7405E-04 | 2.8829E-03 | -1.1708E-03 | 2.8881E-04 | -1.7718E-05 | -1.6187E-05 |
| 5 | 1000 | -3.041E-02 | 3.1361E-02 | -2.3174E-02 | 9.7876E-03 | -1.7271E-03 | 5.2056E-06 | -1.3974E-05 |
| 6 | -8.2884 | -3.5928E-02 | 4.5071E-02 | -2.561E-02 | 8.3912E-03 | -1.3866E-03 | 4.5343E-05 | -1.495E-05 |
| 7 | -9.0795 | 3.1818E-02 | -2.1261E-02 | 2.3553E-02 | -1.24E-02 | 2.8592E-03 | -1.1521E-04 | -3.7178E-05 |
| 8 | -13.034 | -1.2623E-02 | -1.6817E-03 | 2.8697E-03 | -7.5916E-04 | 8.8492E-05 | -1.1455E-04 | 3.876E-05 |
| 9 | -54.871 | 1.8541E-03 | -6.877E-04 | 5.546E-05 | 1.3703E-04 | 4.3897E-05 | -5.6828E-06 | -8.0528E-06 |
| 10 | -22.104 | 3.956E-03 | 8.9573E-04 | 1.3101E-04 | -1.6515E-05 | -1.4373E-08 | 1.7812E-05 | 8.7818E-06 |
| 11 | -197.12 | 3.2049E-03 | -7.7274E-03 | 3.3659E-04 | 2.8976E-04 | -1.4051E-04 | -1.998E-05 | 1.0937E-05 |
| 12 | 6.0256 | -1.121E-02 | -3.6785E-03 | 1.7344E-04 | -7.1863E-04 | -1.5854E-04 | 2.8308E-05 | 1.7939E-05 |
| 13 | 30.875 | -4.8872E-02 | 2.0998E-02 | -6.4894E-03 | -2.791E-03 | 2.6465E-03 | -7.5636E-04 | 8.607E-05 |
| 14 | 5.2902 | -1.0855E-02 | 2.6315E-02 | -2.0447E-02 | 8.2181E-03 | -1.5231E-03 | 9.2683E-05 | 1.0181E-06 |
| 15 | -381.52 | -2.6164E-02 | 1.7807E-02 | -7.515E-03 | 2.4887E-03 | -4.7402E-04 | 3.6673E-05 | -1.925E-07 |
| 16 | -4.8597 | -9.6472E-03 | -4.6873E-03 | -5.5422E-04 | 8.7784E-05 | -8.3567E-06 | 4.5572E-06 | -2.4602E-07 |
| 17 | -5.9892 | 1.8677E-02 | -1.339E-02 | 2.1932E-03 | -1.6149E-04 | 7.6909E-06 | -4.6328E-07 | 1.6883E-08 |
| 18 | 6.1073 | -8.3956E-02 | 1.7059E-02 | -1.1535E-03 | -3.4485E-05 | 9.2851E-06 | -4.8247E-07 | 8.3324E-09 |
| 19 | -1.085 | -8.0236E-02 | 2.055E-02 | -3.946E-03 | 4.8856E-04 | -3.6219E-05 | 1.448E-06 | -2.3839E-08 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 5.5743E-08 | -3.0223E-08 |
| 3 | 3.0871E-07 | -3.6114E-07 |
| 4 | -1.7124E-06 | 6.1878E-07 |
| 5 | -4.3765E-07 | 2.6233E-06 |
| 6 | -6.8477E-06 | 4.3551E-06 |
| 7 | -1.289E-06 | 4.3022E-07 |
| 8 | -1.1502E-06 | -2.0096E-07 |
| 9 | -3.1399E-06 | 4.1426E-07 |
| 10 | 1.3248E-06 | -2.4935E-06 |
| 11 | -4.7484E-07 | 1.9052E-07 |
| 12 | 4.3826E-07 | 3.2422E-07 |
| 13 | 7.3512E-08 | -7.3745E-08 |
| 14 | -8.7094E-08 | -1.2396E-09 |
| 15 | -1.4228E-09 | -2.8491E-09 |
| 16 | 9.9152E-10 | -3.6414E-10 |
| 17 | 6.0159E-12 | 1.8719E-12 |
| 18 | -1.6626E-12 | -2.6141E-13 |
| 19 | -1.0145E-14 | 1.0099E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.257 | mm | 0.021 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the stop is 0.556 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 1.029 leads there.
