# Camera lens, 7 elements, f/1.73

- lens: US11029501B2/table-13
- source: US11029501B2
- example: Table 13, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.75
- f_number: 1.73
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Camera lens assembly". It has 7
elements and 14 aspheric surfaces. The patent prints no focal length; the table gives 3.714 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0801 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.08.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5157 | 0.6697 | 1.55 / 56.1 | element 1, asphere |
| 2 | 5.711 | 0.1101 | air | asphere |
| 3 | 7.6206 | 0.23 | 1.67 / 20.4 | element 2, asphere |
| 4 | 3.2957 | 0.196 | air | asphere |
| 5 | 10.8073 | 0.242 | 1.54 / 56 | element 3, asphere |
| 6 | -168.5487 | 0.1462 | air | asphere |
| 7 | 99 | 0.18 | 1.55 / 56.1 | element 4, asphere |
| 8 | -99 | 0.2 | air | asphere |
| 9 | -99 | 0.2261 | 1.67 / 20.4 | element 5, asphere |
| 10 | 102.5926 | 0.383 | air | asphere |
| 11 | 11.3136 | 0.4502 | 1.55 / 56.1 | element 6, asphere |
| 12 | -2.0281 | 0.14 | air | asphere |
| 13 | 38.586 | 0.5023 | 1.54 / 55.8 | element 7, asphere |
| 14 | 1.1761 | 0.2944 | air | asphere |
| 15 | infinity | 0.21 | 1.52 / 64.2 |  |
| 16 | infinity | 0.38 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.1573 | 6.0551E-04 | 3.0026E-02 | -1.1089E-01 | 2.2595E-01 | -2.6806E-01 | 1.5227E-01 | -6.5149E-03 | -3.9346E-02 | 1.3378E-02 |
| 2 | -25.3165 | -5.2015E-02 | -7.1564E-02 | 3.8739E-01 | -9.9658E-01 | 1.6662E+00 | -1.846E+00 | 1.2664E+00 | -4.8169E-01 | 7.7113E-02 |
| 3 | -26.7073 | -1.1495E-01 | 3.2475E-02 | 1.7174E-01 | 1.1787E-01 | -1.1378E+00 | 2.156E+00 | -2.0803E+00 | 1.0824E+00 | -2.4113E-01 |
| 4 | -1.2712 | -2.8264E-02 | -1.985E-01 | 1.8803E+00 | -8.5804E+00 | 2.6411E+01 | -5.223E+01 | 6.3462E+01 | -4.3093E+01 | 1.2619E+01 |
| 5 | -98.9925 | 3.0428E-02 | -4.1536E-01 | 1.9552E+00 | -9.4253E+00 | 2.991E+01 | -5.9589E+01 | 7.2047E+01 | -4.8233E+01 | 1.378E+01 |
| 6 | -99 | 1.4904E-02 | -5.5515E-01 | 2.4919E+00 | -9.6007E+00 | 2.4377E+01 | -3.9502E+01 | 3.95E+01 | -2.2203E+01 | 5.3444E+00 |
| 7 | 99 | -1.613E-01 | 4.7353E-02 | -2.0712E+00 | 1.0179E+01 | -2.7196E+01 | 4.3871E+01 | -4.1925E+01 | 2.1379E+01 | -4.34E+00 |
| 8 | 6.0311 | -1.0893E-01 | -2.3527E-01 | 3.3539E-01 | -3.9584E-01 | 1.0267E+00 | -2.0499E+00 | 2.2162E+00 | -1.3147E+00 | 3.6598E-01 |
| 9 | -99 | -8.5152E-02 | -1.6386E-01 | 4.5281E-01 | -1.1069E+00 | 2.3641E+00 | -3.2289E+00 | 2.5055E+00 | -1.0116E+00 | 1.6667E-01 |
| 10 | 99 | -9.7417E-02 | -1.5208E-01 | 4.2939E-01 | -9.3997E-01 | 1.6612E+00 | -1.8806E+00 | 1.2458E+00 | -4.3945E-01 | 6.3755E-02 |
| 11 | 45.9948 | 1.4509E-01 | -1.5861E-01 | 1.0665E-01 | -2.031E-01 | 2.4658E-01 | -1.7022E-01 | 6.8455E-02 | -1.4809E-02 | 1.3191E-03 |
| 12 | -22.8255 | 1.3331E-01 | 1.6545E-01 | -3.825E-01 | 2.9365E-01 | -1.1728E-01 | 2.5184E-02 | -2.5474E-03 | 4.5267E-05 | 7.0686E-06 |
| 13 | 99 | -1.0207E-01 | 2.6699E-02 | 6.483E-03 | 1.9414E-02 | -2.1403E-02 | 8.4021E-03 | -1.6344E-03 | 1.5996E-04 | -6.3221E-06 |
| 14 | -6.6817 | -9.0439E-02 | 4.5947E-02 | -2.1362E-02 | 8.8635E-03 | -3.054E-03 | 7.5309E-04 | -1.1683E-04 | 9.984E-06 | -3.5534E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.38 | mm | 0.074 | printed | last thickness of the lens table in text.md |
| f | focal length |  | 3.75 | mm | 0.0445 | printed | Table 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. That makes the calculated focal length 0.9 %
  short (3.714 instead of 3.75 mm). With the usual indices of these plastics, 1.546 for 1.55 and
  1.666 for 1.67, it is 3.757 mm.
- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 3.714 mm follows from the table.
