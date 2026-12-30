# Miniature camera lens, 4 elements, 2.65 mm, f/2.36

- lens: US8908082B2/embodiment-7
- source: US8908082B2
- example: Embodiment 7, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.65
- f_number: 2.36
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging device and mobile
information terminal". It has 4 elements and 8 aspheric surfaces. The focal length is 2.65 mm at
f/2.36.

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
| 2 | 1.476 | 0.62 | 1.533892 / 55.98 | 3 in the patent, element 1, asphere |
| 3 | 8.052 | 0.4 | air | 4 in the patent, asphere |
| 4 | 7.47 | 0.351 | 1.633463 / 23.44 | 5 in the patent, element 2, asphere |
| 5 | 7.051 | 0.255 | air | 6 in the patent, asphere |
| 6 | 4.271 | 0.51 | 1.533892 / 55.98 | 7 in the patent, element 3, asphere |
| 7 | -3.858 | 0.35 | air | 8 in the patent, asphere |
| 8 | 3.504 | 0.38 | 1.533892 / 55.98 | 9 in the patent, element 4, asphere |
| 9 | 0.843 | 0.456 | air | 10 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -9.2856134 | -5.5853104E-02 | 5.4822704E-01 | -4.6816001E-01 | -2.6647853E-01 | -1.2674755E-01 | 1.4970918E+00 | -5.8897772E-01 |
| 3 | 7.7702124 | -2.7454419E-02 | -9.9296948E-02 | -9.1919408E-02 | -4.7232353E-02 | 8.4475808E-02 | -9.1639038E-01 | 5.729518E-01 |
| 4 | -14.718628 | 5.6783412E-02 | -2.7718524E-01 | -9.5738293E-01 | 1.9470629E+00 | 2.29416E-01 | -3.7318661E+00 | -2.3222501E-01 |
| 5 | -3.7576549 | 1.4569583E-01 | -6.8742903E-01 | -4.2366175E-02 | 9.7305669E-01 | -8.9954476E-02 | -1.4303081E+00 | -4.4183625E-02 |
| 6 | -0.47239479 | 2.1006921E-01 | -4.9702535E-01 | 1.9748522E-01 | 3.2134083E-02 | -2.741044E-02 | -1.1298202E-01 | 2.3348291E-01 |
| 7 | -4.5559493 | 7.2337725E-02 | 2.7655364E-01 | -3.4892422E-01 | 6.9784557E-02 | 1.1926068E-01 | -4.9486173E-02 | -3.9936559E-02 |
| 8 | 0.0359865 | -9.7897414E-02 | -2.1872276E-01 | -2.5470828E-02 | 1.875195E-01 | -1.2616736E-02 | -6.4198229E-02 | 3.548716E-04 |
| 9 | -5.4626661 | 2.7707333E-02 | -1.5613596E-01 | -2.8170487E-04 | 9.397419E-02 | -7.6624708E-03 | -2.1641701E-02 | -1.4325683E-03 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | -2.4827063E+00 | 1.7567785E+00 | 2.9943378E-01 | -5.0148823E-12 | -1.3705198E+00 | -2.5146412E-28 | 5.5355197E-01 |
| 3 | 9.3721561E-01 | -3.8305111E-01 | -2.1131148E+00 | -1.5716508E-25 | 1.833577E+00 | -2.5146412E-28 | -5.1534819E-01 |
| 4 | 5.4436951E+00 | -1.1107211E-01 | -5.6755063E+00 | 0 | 3.8815535E+00 | 0 | -1.5524709E+00 |
| 5 | 1.9220979E+00 | 4.5621112E-02 | -1.4069727E+00 | 0 | 7.1242492E-01 | 0 | -1.9401883E-01 |
| 6 | -1.2514579E-01 | 6.2275214E-03 | 3.4762304E-03 | 0 | 5.7650225E-03 | 0 | -3.3255713E-03 |
| 7 | 1.4031392E-02 | 6.3719484E-03 | 3.0937212E-03 | 0 | -2.4707841E-03 | 0 | 2.7925553E-04 |
| 8 | 1.8725334E-02 | 4.6624487E-04 | -3.0883719E-03 | -5.9914603E-05 | 1.2891564E-04 | -2.5146412E-28 | 1.6832092E-05 |
| 9 | 1.1309248E-03 | 3.958114E-04 | 8.2903232E-04 | 3.3156231E-06 | -2.4623017E-04 | -2.5146412E-28 | 2.3283048E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.65 | mm | 0.0106 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives a plane at the vertex of element 1, then the aperture stop 0.108 mm behind it,
  then element 1 0.108 mm back. So the stop is a ring around element 1, 0.108 mm behind its vertex.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
