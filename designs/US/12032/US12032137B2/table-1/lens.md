# Camera lens, 5 elements, 17.35 mm

- lens: US12032137B2/table-1
- source: US12032137B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.35
- half_field_deg: 14.35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 17.35 mm, with a half field of 14.35
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7717 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 14.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.8844 | 1.88 | 1.54 / 56.1 | element 1, asphere |
| 2 | -24.5090 | 0.05 | air | asphere |
| 3 | 313.9916 | 0.52 | 1.65 / 23.5 | element 2, asphere |
| 4 | 5.0345 | 1.2259 | air | asphere |
| 5 | -57.2329 | 0.73 | 1.65 / 23.5 | element 3, asphere |
| 6 | -7.7102 | 0.05 | air | asphere |
| 7 | 20.0943 | 0.64 | 1.54 / 56.1 | element 4, asphere |
| 8 | 5.8393 | 1.5441 | air | asphere |
| 9 | 16.9378 | 0.71 | 1.54 / 56.1 | element 5, asphere |
| 10 | 9.0427 | 5.7708 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 1.8709 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.0785 | 4.2972E-03 | -1.3833E-04 | 4.0303E-05 | -2.0939E-05 | 7.6629E-06 | -1.8859E-06 | 2.2778E-07 | -1.0568E-08 | -7.0272E-11 |
| 2 | 98.858 | -1.0839E-02 | 2.0895E-02 | -1.8049E-02 | 1.072E-02 | -4.4153E-03 | 1.1981E-03 | -2.0141E-04 | 1.8922E-05 | -7.5864E-07 |
| 3 | 8.2758 | -2.3427E-02 | 2.5229E-02 | -1.9189E-02 | 1.0921E-02 | -4.4784E-03 | 1.2384E-03 | -2.1449E-04 | 2.0852E-05 | -8.6682E-07 |
| 4 | -0.4055 | -1.5687E-02 | 9.2062E-03 | -5.0414E-03 | 2.5241E-03 | -1.1182E-03 | 3.8899E-04 | -8.8753E-05 | 1.1285E-05 | -6.0045E-07 |
| 5 | 56.0406 | 1.3714E-02 | -6.8054E-03 | 1.1638E-02 | -1.2927E-02 | 8.3056E-03 | -3.2635E-03 | 7.7604E-04 | -1.0281E-04 | 5.8297E-06 |
| 6 | -25.0262 | -1.0501E-02 | 9.9159E-03 | 3.0513E-02 | -5.8173E-02 | 4.6813E-02 | -2.1298E-02 | 5.6797E-03 | -8.2841E-04 | 5.1034E-05 |
| 7 | 98.9999 | -5.2897E-02 | 2.1096E-02 | 4.379E-02 | -8.3942E-02 | 6.8849E-02 | -3.2148E-02 | 8.8216E-03 | -1.3247E-03 | 8.3957E-05 |
| 8 | -0.5634 | -3.6144E-02 | 9.0999E-03 | 1.6883E-02 | -2.6517E-02 | 2.0907E-02 | -9.8846E-03 | 2.8092E-03 | -4.4028E-04 | 2.9129E-05 |
| 9 | -18.2986 | -2.5196E-02 | 2.3955E-03 | -1.2089E-04 | 1.0249E-03 | -9.6839E-04 | 4.4017E-04 | -1.1051E-04 | 1.4859E-05 | -8.4167E-07 |
| 10 | -32.3859 | -1.6397E-02 | 5.9696E-04 | 1.0888E-03 | -5.7333E-04 | 1.5747E-04 | -2.2793E-05 | 8.4294E-07 | 2.1156E-07 | -2.2498E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.35 | mm | 0.102 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.646 for 1.65 / 23.5
  the focal length is 17.33 mm and the rays meet; with the printed ones it is 17.44 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
