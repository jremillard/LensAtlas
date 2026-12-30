# Miniature camera lens, 4 elements, 2.88 mm, f/2.58

- lens: US8908082B2/embodiment-5
- source: US8908082B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.88
- f_number: 2.58
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging device and mobile
information terminal". It has 4 elements and 8 aspheric surfaces. The focal length is 2.88 mm at
f/2.58.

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
| 2 | 1.322 | 0.635 | 1.533892 / 55.98 | 3 in the patent, element 1, asphere |
| 3 | 7.488 | 0.4 | air | 4 in the patent, asphere |
| 4 | -4.956 | 0.35 | 1.633463 / 23.44 | 5 in the patent, element 2, asphere |
| 5 | 9.419 | 0.21 | air | 6 in the patent, asphere |
| 6 | 4.02 | 0.568 | 1.533892 / 55.98 | 7 in the patent, element 3, asphere |
| 7 | -1.493 | 0.324 | air | 8 in the patent, asphere |
| 8 | 14.559 | 0.38 | 1.533892 / 55.98 | 9 in the patent, element 4, asphere |
| 9 | 0.886 | 0.35 | air | 10 in the patent, asphere |
| 10 | infinity | 0.3 | 1.51872 / 64.2 | 11 in the patent |
| 11 | infinity | 0.08 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -9.0528721 | -1.2338742E-02 | 5.6782239E-01 | -3.7502224E-01 | -3.0280973E-01 | -2.4267178E-01 | 1.4865684E+00 | -2.4475783E-01 |
| 3 | 3.0896744 | -1.3940438E-02 | -8.9543092E-02 | -5.1821135E-02 | -2.0118481E-02 | 8.0806485E-02 | -9.341842E-01 | 5.3746593E-01 |
| 4 | -16.688827 | -3.4526961E-02 | -2.7293518E-01 | -1.0419639E+00 | 1.9132663E+00 | 2.4194059E-01 | -3.6950646E+00 | -1.9226422E-01 |
| 5 | -22.82529 | 9.0367483E-02 | -7.3946263E-01 | -4.963064E-03 | 9.8598525E-01 | -9.251005E-02 | -1.4264833E+00 | -3.3298737E-02 |
| 6 | 1.3392028 | 1.2128543E-01 | -2.8415632E-01 | 6.3320003E-02 | 6.8794504E-02 | -7.9511834E-03 | -1.7142495E-01 | 2.2707946E-01 |
| 7 | -4.8930828 | 2.8872076E-02 | 2.6195944E-01 | -2.6862966E-01 | 6.2040482E-02 | 9.7579962E-02 | -5.5737719E-02 | -4.0056274E-02 |
| 8 | -12.057265 | -1.352248E-01 | -1.5733941E-01 | -1.1535276E-02 | 1.7698565E-01 | -1.0526541E-02 | -6.3806001E-02 | 2.4278464E-04 |
| 9 | -5.8821333 | -9.2354847E-02 | -2.8494986E-02 | -2.3370426E-02 | 7.0818547E-02 | -8.5988154E-03 | -2.0176358E-02 | 5.3921939E-04 |

| surface | A10 | A11 | A12 | A13 | A14 | A16 |
|---|---|---|---|---|---|---|
| 2 | -2.4827063E+00 | 1.7567785E+00 | 2.9943398E-01 | 0 | -1.3705198E+00 | 5.5355197E-01 |
| 3 | 8.7114331E-01 | -3.8305111E-01 | -2.1131147E+00 | 0 | 1.833577E+00 | -5.1534819E-01 |
| 4 | 5.4400248E+00 | -1.1123322E-01 | -5.6755133E+00 | 0 | 3.8815535E+00 | -1.5524709E+00 |
| 5 | 1.9520502E+00 | 6.9864313E-02 | -1.406979E+00 | 0 | 7.1242487E-01 | -1.9401883E-01 |
| 6 | -1.0717888E-01 | 6.6981361E-03 | 3.0803801E-03 | 0 | 5.7650225E-03 | -3.3255713E-03 |
| 7 | 1.9386598E-02 | 5.4281796E-03 | 3.0528557E-03 | 0 | -2.4707841E-03 | 2.7925553E-04 |
| 8 | 1.8343054E-02 | 4.3602051E-04 | -3.0930701E-03 | -4.510265E-05 | 1.2891564E-04 | 1.6832092E-05 |
| 9 | 1.7419912E-03 | 2.0047037E-04 | 6.9953237E-04 | 2.9454562E-06 | -2.4623017E-04 | 2.3283048E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.88 | mm | 0.0115 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives a plane at the vertex of element 1, then the aperture stop 0.108 mm behind it,
  then element 1 0.108 mm back. So the stop is a ring around element 1, 0.108 mm behind its vertex.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
