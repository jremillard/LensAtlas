# Miniature camera lens, 6 elements, 5.99 mm, f/2.18

- lens: US11698514B2/table-25
- source: US11698514B2
- example: Table 25, TABLE-US-00025 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.99
- f_number: 2.18
- half_field_deg: 22.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Imaging lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 5.99 mm at f/2.18, with a half field
of 22.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7412 behind surface 1, as printed in the patent.
- F-number 2.18 (focal length divided by entrance pupil diameter).
- Half field: 22.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5571 | 1.1413 | 1.55 / 56.1 | element 1, asphere |
| 2 | -10.7741 | 0.1126 | air | asphere |
| 3 | -8.2795 | 0.24 | 1.67 / 19.4 | element 2, asphere |
| 4 | 4.1135 | 0.5969 | air | asphere |
| 5 | -5.7635 | 0.2868 | 1.67 / 20.4 | element 3, asphere |
| 6 | -2.6692 | 0.0662 | air | asphere |
| 7 | -4.9761 | 0.24 | 1.55 / 56.1 | element 4, asphere |
| 8 | 4.9408 | 0.6234 | air | asphere |
| 9 | -12.0000 | 0.3516 | 1.55 / 56.1 | element 5, asphere |
| 10 | -10.0000 | 0.6056 | air | asphere |
| 11 | -4.7234 | 0.4556 | 1.64 / 23.5 | element 6, asphere |
| 12 | -63.7579 | 0.0641 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.546 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.3075 | 1.1673E-02 | -1.9748E-02 | 6.584E-02 | -1.0665E-01 | 1.0841E-01 | -6.9451E-02 | 2.7579E-02 | -6.1194E-03 | 5.3379E-04 |
| 2 | 24.5365 | -2.0755E-02 | 2.0302E-01 | -5.4856E-01 | 1.0145E+00 | -1.2966E+00 | 1.0965E+00 | -5.8197E-01 | 1.7468E-01 | -2.2487E-02 |
| 3 | -38.67 | -1.0692E-01 | 3.9744E-01 | -8.4057E-01 | 1.2415E+00 | -1.2748E+00 | 8.8021E-01 | -3.8706E-01 | 9.8573E-02 | -1.1127E-02 |
| 4 | -67.9124 | 8.7E-03 | 1.6831E-01 | -6.5636E-01 | 1.6668E+00 | -2.8669E+00 | 3.179E+00 | -2.1609E+00 | 8.165E-01 | -1.3237E-01 |
| 5 | -16.5784 | -1.0211E-01 | 2.0479E-01 | -1.6168E+00 | 7.8901E+00 | -2.6264E+01 | 5.302E+01 | -6.3817E+01 | 4.206E+01 | -1.1642E+01 |
| 6 | -68.2916 | -5.1157E-01 | 2.7447E+00 | -1.0923E+01 | 3.2144E+01 | -6.6327E+01 | 9.0747E+01 | -7.8483E+01 | 3.8857E+01 | -8.365E+00 |
| 7 | -60.9896 | -4.1803E-01 | 1.816E+00 | -6.4824E+00 | 1.8158E+01 | -3.4677E+01 | 4.3248E+01 | -3.422E+01 | 1.5661E+01 | -3.1466E+00 |
| 8 | -13.4734 | -2.5653E-01 | 5.7565E-01 | -1.2022E+00 | 2.4843E+00 | -3.599E+00 | 3.5145E+00 | -2.2697E+00 | 8.7046E-01 | -1.4702E-01 |
| 9 | 0 | -1.1102E-02 | -1.4686E-03 | -5.7951E-03 | -1.7258E-02 | 7.2029E-02 | -7.4029E-02 | 3.4779E-02 | -7.9082E-03 | 7.0952E-04 |
| 10 | 0 | 1.4203E-02 | -1.2835E-02 | 2.5347E-02 | -4.6291E-02 | 4.7611E-02 | -2.6929E-02 | 8.478E-03 | -1.4198E-03 | 1.014E-04 |
| 11 | 1.0399 | -8.3692E-02 | 4.9367E-02 | 7.2921E-03 | -2.3022E-02 | 1.2127E-02 | -3.1466E-03 | 4.3671E-04 | -2.9222E-05 | 6.1494E-07 |
| 12 | 0 | -1.3203E-01 | 1.0462E-01 | -9.2461E-02 | 7.05E-02 | -3.7857E-02 | 1.2963E-02 | -2.6915E-03 | 3.0773E-04 | -1.4698E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.99 | mm | 0.249 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.545 for 1.55 / 56.1,
  1.644 for 1.64 / 23.5, 1.671 for 1.67 / 19.4, 1.667 for 1.67 / 20.4 the focal length is 5.954 mm
  and the rays meet; with the printed ones it is 5.758 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
