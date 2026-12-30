# Miniature camera lens, 6 elements, 5.99 mm, f/2.19

- lens: US11698514B2/table-31
- source: US11698514B2
- example: Table 31, TABLE-US-00031 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.99
- f_number: 2.19
- half_field_deg: 22.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Imaging lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 5.99 mm at f/2.19, with a half field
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
- F-number 2.19 (focal length divided by entrance pupil diameter).
- Half field: 22.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5205 | 1.1614 | 1.55 / 56.1 | element 1, asphere |
| 2 | -12.7212 | 0.131 | air | asphere |
| 3 | -9.5843 | 0.24 | 1.67 / 19.4 | element 2, asphere |
| 4 | 3.8364 | 0.6068 | air | asphere |
| 5 | -5.7528 | 0.2568 | 1.67 / 20.4 | element 3, asphere |
| 6 | -2.8170 | 0.0383 | air | asphere |
| 7 | -7.4557 | 0.24 | 1.55 / 56.1 | element 4, asphere |
| 8 | 4.0493 | 0.606 | air | asphere |
| 9 | -8.0478 | 0.2951 | 1.55 / 56.1 | element 5, asphere |
| 10 | 21.5088 | 0.4604 | air | asphere |
| 11 | -20.0000 | 0.6987 | 1.64 / 23.5 | element 6, asphere |
| 12 | -18.0000 | 0.0569 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.5387 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.3036 | 1.067E-02 | -1.8313E-02 | 6.1371E-02 | -9.4368E-02 | 8.1675E-02 | -3.3965E-02 | 1.304E-03 | 3.9046E-03 | -9.946E-04 |
| 2 | 26.3829 | -1.3915E-02 | 1.4631E-01 | -3.4414E-01 | 5.8273E-01 | -7.0391E-01 | 5.6469E-01 | -2.8189E-01 | 7.8318E-02 | -9.1421E-03 |
| 3 | -36.0804 | -1.1458E-01 | 4.0186E-01 | -8.2412E-01 | 1.2883E+00 | -1.5234E+00 | 1.2778E+00 | -6.9839E-01 | 2.1969E-01 | -2.9794E-02 |
| 4 | -70.3753 | 2.1342E-02 | 8.6659E-02 | -4.2165E-01 | 1.409E+00 | -3.1561E+00 | 4.3999E+00 | -3.6705E+00 | 1.6771E+00 | -3.2362E-01 |
| 5 | -10.786 | -6.4833E-02 | -3.2556E-01 | 3.1387E+00 | -1.6588E+01 | 4.9346E+01 | -9.1412E+01 | 1.0308E+02 | -6.4687E+01 | 1.7293E+01 |
| 6 | -86.042 | -4.9545E-01 | 2.4946E+00 | -7.3295E+00 | 1.3652E+01 | -1.6156E+01 | 1.1866E+01 | -5.7961E+00 | 2.2251E+00 | -5.4199E-01 |
| 7 | -68.3678 | -4.1243E-01 | 1.3849E+00 | -2.2532E+00 | -1.8697E+00 | 1.817E+01 | -3.8496E+01 | 4.0066E+01 | -2.1331E+01 | 4.6819E+00 |
| 8 | -19.1354 | -2.7509E-01 | 6.2655E-01 | -1.2839E+00 | 2.4907E+00 | -3.4035E+00 | 3.2992E+00 | -2.2755E+00 | 9.7727E-01 | -1.8751E-01 |
| 9 | 0 | -8.2191E-03 | -2.71E-02 | 6.5198E-02 | -1.2423E-01 | 1.7462E-01 | -1.3634E-01 | 5.7654E-02 | -1.252E-02 | 1.0994E-03 |
| 10 | 0 | -3.9498E-03 | 7.8295E-03 | -3.542E-02 | 3.9766E-02 | -2.5125E-02 | 1.0991E-02 | -3.4307E-03 | 6.5097E-04 | -5.3346E-05 |
| 11 | 18.1038 | -4.0874E-02 | 3.7101E-02 | -1.4797E-02 | -1.5647E-03 | 3.739E-03 | -1.5004E-03 | 2.9185E-04 | -2.8615E-05 | 1.1312E-06 |
| 12 | 0 | -7.7477E-02 | 4.8171E-02 | -3.2081E-02 | 1.8714E-02 | -8.7712E-03 | 2.8433E-03 | -5.7938E-04 | 6.6241E-05 | -3.1889E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.99 | mm | 0.212 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.545 for 1.55 / 56.1,
  1.639 for 1.64 / 23.5, 1.671 for 1.67 / 19.4, 1.667 for 1.67 / 20.4 the focal length is 5.959 mm
  and the rays meet; with the printed ones it is 5.793 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
