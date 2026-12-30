# Camera lens, 8 elements, 3.9 mm, f/1.7

- lens: US11493733B2/example-7
- source: US11493733B2
- example: Example 7, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.94
- f_number: 1.7
- half_field_deg: 36.15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging lens assembly".
It has 8 elements and 16 aspheric surfaces. The focal length is 3.94 mm at f/1.7, with a half field
of 36.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.079 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8456 | 0.6537 | 1.55 / 56.1 | element 1, asphere |
| 2 | 13.4064 | 0.162 | air | asphere |
| 3 | -491.801 | 0.235 | 1.67 / 20.4 | element 2, asphere |
| 4 | 9.4386 | 0.035 | air | asphere |
| 5 | 5.3846 | 0.23 | 1.67 / 20.4 | element 3, asphere |
| 6 | 3.9481 | 0.2115 | air | asphere |
| 7 | 9.9285 | 0.3904 | 1.55 / 56.1 | element 4, asphere |
| 8 | -9.9856 | 0.1026 | air | asphere |
| 9 | 13.3921 | 0.2316 | 1.67 / 20.4 | element 5, asphere |
| 10 | 9.0399 | 0.1756 | air | asphere |
| 11 | 22.508 | 0.25 | 1.67 / 20.4 | element 6, asphere |
| 12 | 11.888 | 0.2219 | air | asphere |
| 13 | 9.7507 | 0.3648 | 1.55 / 56.1 | element 7, asphere |
| 14 | -2.0485 | 0.3749 | air | asphere |
| 15 | -3.3846 | 0.3269 | 1.54 / 55.7 | element 8, asphere |
| 16 | 1.7505 | 0.2506 | air | asphere |
| 17 | infinity | 0.11 | 1.52 / 64.2 |  |
| 18 | infinity | 0.5034 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.1288 | -1.281E-02 | 3.753E-03 | -2.748E-02 | 2.7024E-02 | -9.35E-03 | -1.41E-02 | 1.6633E-02 | -6.82E-03 | 1.035E-03 |
| 2 | 28.9758 | -4.491E-02 | -2.101E-02 | 1.8071E-01 | -4.6625E-01 | 7.0588E-01 | -6.6255E-01 | 3.7771E-01 | -1.1978E-01 | 1.623E-02 |
| 3 | -99 | -5.337E-02 | 7.1669E-02 | -6.37E-03 | -1.8554E-01 | 5.2613E-01 | -7.8913E-01 | 6.7978E-01 | -3.1787E-01 | 6.3041E-02 |
| 4 | -23.3995 | 1.4814E-02 | -1.9408E-01 | 6.954E-01 | -2.944E+00 | 7.6816E+00 | -1.1556E+01 | 1.0069E+01 | -4.7583E+00 | 9.4863E-01 |
| 5 | -19.9548 | 4.6192E-02 | -1.9492E-01 | 5.5552E-01 | -2.953E+00 | 8.7412E+00 | -1.3947E+01 | 1.2624E+01 | -6.1555E+00 | 1.2583E+00 |
| 6 | 0.8729 | -1.081E-02 | -1.0047E-01 | 7.978E-01 | -3.4857E+00 | 8.5119E+00 | -1.2051E+01 | 9.9499E+00 | -4.4005E+00 | 7.9668E-01 |
| 7 | 70.067 | -1.0619E-01 | 1.4868E-01 | -9.6995E-01 | 3.5809E+00 | -8.7695E+00 | 1.3705E+01 | -1.317E+01 | 7.1646E+00 | -1.6817E+00 |
| 8 | 65.638 | -2.0752E-01 | 1.4012E-01 | -2.7974E-01 | 3.6432E-01 | -3.8217E-01 | 4.5132E-01 | -5.2573E-01 | 3.9718E-01 | -1.2714E-01 |
| 9 | 9.4624 | -2.7649E-01 | 3.4215E-01 | -1.3004E+00 | 2.9605E+00 | -4.0024E+00 | 2.8676E+00 | -5.9364E-01 | -4.4482E-01 | 2.0892E-01 |
| 10 | 6.5359 | -1.5356E-01 | 1.2677E-01 | -1.4453E-01 | -4.0713E-01 | 1.5763E+00 | -2.4146E+00 | 1.9632E+00 | -8.3514E-01 | 1.4705E-01 |
| 11 | 60.0963 | -1.8947E-01 | 2.6776E-01 | -1.0345E-01 | -6.0654E-01 | 1.379E+00 | -1.4668E+00 | 8.4839E-01 | -2.5455E-01 | 3.1119E-02 |
| 12 | -99 | -2.0787E-01 | 1.2211E-01 | 1.5378E-01 | -6.5264E-01 | 9.8613E-01 | -8.3278E-01 | 4.0496E-01 | -1.0491E-01 | 1.1187E-02 |
| 13 | 32.3567 | 1.1424E-02 | -1.5693E-01 | 1.684E-01 | -1.3634E-01 | 7.4135E-02 | -2.213E-02 | -3.29E-03 | 4.451E-03 | -8.4E-04 |
| 14 | -21.295 | -6.554E-02 | 2.4689E-01 | -5.8427E-01 | 7.6178E-01 | -5.8569E-01 | 2.7177E-01 | -7.493E-02 | 1.133E-02 | -7.3E-04 |
| 15 | -1.1194 | -1.928E-01 | 5.1193E-02 | 1.6522E-02 | 4.569E-03 | -1.055E-02 | 4.337E-03 | -8.4E-04 | 8.06E-05 | -3.1E-06 |
| 16 | -10.9739 | -1.4306E-01 | 9.1652E-02 | -4.305E-02 | 1.4437E-02 | -3.42E-03 | 5.34E-04 | -5E-05 | 2.53E-06 | -5.8E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.94 | mm | 0.0558 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. That makes the calculated focal length 1.1 %
  short (3.895 instead of 3.94 mm). With the usual indices of these plastics, 1.546 for 1.55 and
  1.666 for 1.67, it is 3.945 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
