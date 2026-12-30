# Miniature camera lens, 4 elements, 2.7 mm, f/2.39

- lens: US8908082B2/embodiment-6
- source: US8908082B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.7
- f_number: 2.39
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging device and mobile
information terminal". It has 4 elements and 8 aspheric surfaces. The focal length is 2.7 mm at
f/2.39.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.108 | air | stop |
| 2 | 1.311 | 0.62 | 1.533892 / 55.98 | 3 in the patent, element 1, asphere |
| 3 | 7.854 | 0.401 | air | 4 in the patent, asphere |
| 4 | -5.669 | 0.355 | 1.633463 / 23.44 | 5 in the patent, element 2, asphere |
| 5 | 8.23 | 0.222 | air | 6 in the patent, asphere |
| 6 | 3.5 | 0.563 | 1.533892 / 55.98 | 7 in the patent, element 3, asphere |
| 7 | -1.514 | 0.331 | air | 8 in the patent, asphere |
| 8 | 27.55 | 0.393 | 1.533892 / 55.98 | 9 in the patent, element 4, asphere |
| 9 | 0.871 | 0.508 | air | 10 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -9.1603946 | -1.1694999E-02 | 5.6896742E-01 | -3.746843E-01 | -3.0454624E-01 | -2.4943328E-01 | 1.4702127E+00 | -2.7611724E-01 |
| 3 | 3.0920418 | -1.3022885E-02 | -9.1477669E-02 | -5.6149675E-02 | -4.1094439E-02 | 5.777754E-02 | -9.4648257E-01 | 5.487142E-01 |
| 4 | -16.6884 | -8.8566384E-03 | -2.9158874E-01 | -1.0505265E+00 | 1.915566E+00 | 2.5212638E-01 | -3.7072786E+00 | -2.1060902E-01 |
| 5 | -1.76205498 | 9.9575501E-02 | -7.3660248E-01 | -7.8785101E-03 | 9.8284981E-01 | -9.3521328E-02 | -1.4240651E+00 | -2.5861941E-02 |
| 6 | 1.3393591 | 1.1562715E-01 | -2.8403461E-01 | 6.7245531E-02 | 7.1095838E-02 | -6.3208286E-03 | -1.6999207E-01 | 2.278316E-01 |
| 7 | -4.8928334 | 2.3377802E-02 | 2.6438606E-01 | -2.6603805E-01 | 6.3649841E-02 | 9.8190394E-02 | -5.5726696E-02 | -4.0232108E-02 |
| 8 | -12.056798 | -1.2722516E-01 | -1.553531E-01 | -1.1098957E-02 | 1.7644727E-01 | -1.0506658E-02 | -6.3804388E-02 | 2.4019079E-04 |
| 9 | -5.7046216 | -8.0109382E-02 | -3.0834281E-02 | -2.6466675E-02 | 6.9497366E-02 | -8.7954097E-03 | -2.0138791E-02 | 6.008269E-04 |

| surface | A10 | A11 | A12 | A13 | A14 | A16 |
|---|---|---|---|---|---|---|
| 2 | -2.4827063E+00 | 1.7567785E+00 | 2.9943398E-01 | 0 | -1.3705198E+00 | 5.5355197E-01 |
| 3 | 9.1339186E-01 | -3.8305111E-01 | -2.1131147E+00 | 0 | 1.833577E+00 | -5.1534819E-01 |
| 4 | 5.4400248E+00 | -1.1123322E-01 | -5.6755133E+00 | 0 | 3.8815535E+00 | -1.5524709E+00 |
| 5 | 1.9519271E+00 | 6.9864313E-02 | -1.406979E+00 | 0 | 7.1242487E-01 | -1.9401883E-01 |
| 6 | -1.0732414E-01 | 6.6612657E-03 | 3.0990097E-03 | 0 | 5.7650225E-03 | -3.3255713E-03 |
| 7 | 1.9259687E-02 | 5.2899585E-03 | 3.0432728E-03 | 0 | -2.4707841E-03 | 2.7925553E-04 |
| 8 | 1.8340038E-02 | 4.3511741E-04 | -3.0906555E-03 | -4.4748489E-05 | 1.2891564E-04 | 1.6832092E-05 |
| 9 | 1.7861753E-03 | 2.1195039E-04 | 6.9941739E-04 | 3.0355109E-06 | -2.4623017E-04 | 2.3283048E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.7 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives a plane at the vertex of element 1, then the aperture stop 0.108 mm behind it,
  then element 1 0.108 mm back. So the stop is a ring around element 1, 0.108 mm behind its vertex.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
