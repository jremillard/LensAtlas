# Miniature camera lens, 5 elements, 3.98 mm, f/1.8

- lens: US11029494B2/table-7
- source: US11029494B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.98
- f_number: 1.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.98 mm at f/1.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4358 behind surface 1, as printed in the patent.
- F-number 1.8 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4395 | 0.7603 | 1.55 / 56.1 | element 1, asphere |
| 2 | 3.4104 | 0.0231 | air | asphere |
| 3 | 3.7874 | 0.246 | 1.67 / 20.4 | element 2, asphere |
| 4 | 3.3167 | 0.4721 | air | asphere |
| 5 | -15.0718 | 0.4003 | 1.55 / 56.1 | element 3, asphere |
| 6 | 221.4211 | 0.2781 | air | asphere |
| 7 | 233.3901 | 0.5461 | 1.55 / 56.1 | element 4, asphere |
| 8 | -1.4613 | 0.4579 | air | asphere |
| 9 | -0.8582 | 0.4007 | 1.54 / 55.9 | element 5, asphere |
| 10 | -3.1413 | 0.3618 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.3432 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.3972 | -1.142E-02 | 2.0312E-01 | -1.0321E+00 | 3.0755E+00 | -5.6766E+00 | 6.5164E+00 | -4.5506E+00 | 1.7555E+00 | -2.8559E-01 |
| 2 | -86.8528 | -1.9489E-01 | -6.2836E-01 | 5.4208E+00 | -1.6531E+01 | 2.8752E+01 | -3.1017E+01 | 2.0535E+01 | -7.6458E+00 | 1.225E+00 |
| 3 | -44.592 | -2.6756E-01 | -1.1171E-01 | 4.6191E+00 | -1.6919E+01 | 3.3469E+01 | -4.0617E+01 | 3.0221E+01 | -1.2628E+01 | 2.267E+00 |
| 4 | 11.2116 | -2.0743E-02 | 1.8765E-02 | 7.4443E-01 | -6.9738E-01 | -6.985E+00 | 2.5775E+01 | -3.8576E+01 | 2.7469E+01 | -7.533E+00 |
| 5 | -90.2334 | -2.1772E-01 | 5.1731E-01 | -2.0694E+00 | 4.4244E+00 | -3.4059E+00 | -6.0195E+00 | 1.6915E+01 | -1.5499E+01 | 5.2171E+00 |
| 6 | -99 | -1.721E-01 | 1.4519E-01 | -6.2394E-01 | 1.782E+00 | -3.346E+00 | 3.9183E+00 | -2.7693E+00 | 1.0848E+00 | -1.7896E-01 |
| 7 | 99 | -1.5142E-01 | 3.4726E-01 | -9.639E-01 | 1.4375E+00 | -1.3172E+00 | 7.1265E-01 | -2.0425E-01 | 2.4366E-02 | -2.3484E-04 |
| 8 | -1.281 | 2.9501E-02 | -5.333E-02 | 1.7671E-01 | -3.5434E-01 | 3.6733E-01 | -2.0514E-01 | 6.3388E-02 | -1.0264E-02 | 6.8155E-04 |
| 9 | -3.7142 | -1.7091E-02 | -8.5953E-02 | 1.0673E-01 | -5.0251E-02 | 1.2274E-02 | -1.541E-03 | 6.1942E-05 | 5.8585E-06 | -5.354E-07 |
| 10 | -99 | 5.8521E-02 | -9.6404E-02 | 6.3492E-02 | -2.5666E-02 | 6.5375E-03 | -1.0483E-03 | 1.0143E-04 | -5.2616E-06 | 1.0763E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.98 | mm | 0.0547 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.9,
  1.545 for 1.55 / 56.1, 1.666 for 1.67 / 20.4 the focal length is 3.985 mm and the rays meet; with
  the printed ones it is 3.932 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
