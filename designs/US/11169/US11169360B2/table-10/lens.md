# Miniature camera lens, 5 elements, 5.56 mm, f/2.67

- lens: US11169360B2/table-10
- source: US11169360B2
- example: Table 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.56
- f_number: 2.67
- half_field_deg: 29.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Camera lens assembly
comprising four lenses of +-+-, five lenses of +-+-, six lenses of +-+-+-, or seven lenses of
+-++++-, refractive powers". It has 5 elements and 10 aspheric surfaces. The focal length is 5.56 mm
at f/2.67, with a half field of 29.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4219 behind surface 1, as printed in the patent.
- F-number 2.67 (focal length divided by entrance pupil diameter).
- Half field: 29.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4980 | 0.6897 | 1.54 / 55.9 | element 1, asphere |
| 2 | -112.2532 | 0.1102 | air | asphere |
| 3 | 10.1038 | 0.285 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.1839 | 0.2605 | air | asphere |
| 5 | 9.5515 | 0.3 | 1.55 / 56.1 | element 3, asphere |
| 6 | 5.4027 | 0.3812 | air | asphere |
| 7 | -59.2435 | 0.3753 | 1.67 / 20.4 | element 4, asphere |
| 8 | -6.6612 | 1.6431 | air | asphere |
| 9 | -3.1489 | 0.349 | 1.54 / 55.9 | element 5, asphere |
| 10 | 18.3223 | 0.0748 | air | asphere |
| 11 | infinity | 0.3 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.5312 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.1679 | -1.5443E-03 | 1.3568E-01 | -6.6622E-01 | 2.0385E+00 | -3.9189E+00 | 4.7932E+00 | -3.6121E+00 | 1.5322E+00 | -2.807E-01 |
| 2 | 99 | 1.3887E-01 | -4.0125E-01 | 1.4187E+00 | -4.3825E+00 | 9.7998E+00 | -1.4395E+01 | 1.3049E+01 | -6.6181E+00 | 1.4342E+00 |
| 3 | 82.0781 | 1.0709E-01 | -3.6251E-01 | 7.4871E-01 | -8.3816E-01 | 2.13E-01 | 9.9784E-01 | -1.9762E+00 | 1.6269E+00 | -5.193E-01 |
| 4 | 3.7458 | -1.0296E-02 | -2.4768E-01 | 1.3181E+00 | -5.8273E+00 | 2.2035E+01 | -5.3967E+01 | 7.928E+01 | -6.4086E+01 | 2.1942E+01 |
| 5 | 53.9909 | -5.5188E-02 | -1.7168E-02 | 4.5043E-01 | -1.4416E+00 | 4.52E+00 | -7.973E+00 | 6.806E+00 | -2.0444E+00 | -2.024E-01 |
| 6 | 8.5361 | 1.0298E-02 | -3.0702E-01 | 2.3762E+00 | -9.5315E+00 | 2.4987E+01 | -4.1131E+01 | 4.0797E+01 | -2.233E+01 | 5.1988E+00 |
| 7 | 99 | 4.1838E-03 | 1.3901E-02 | -1.1265E-01 | 3.6148E-01 | -5.1416E-01 | 4.376E-01 | -2.3702E-01 | 7.3439E-02 | -9.6025E-03 |
| 8 | -35.21 | -3.9837E-03 | 3.537E-02 | -8.3153E-02 | 1.3928E-01 | -1.2319E-01 | 7.8192E-02 | -3.867E-02 | 1.1506E-02 | -1.3954E-03 |
| 9 | -0.2639 | -1.3228E-01 | 1.1678E-01 | -1.1912E-01 | 9.7756E-02 | -5.6847E-02 | 2.196E-02 | -5.1636E-03 | 6.6032E-04 | -3.5143E-05 |
| 10 | 60.6008 | -1.3815E-01 | 1.0055E-01 | -6.6963E-02 | 2.9015E-02 | -8.1698E-03 | 1.5052E-03 | -1.8356E-04 | 1.4835E-05 | -6.4184E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.56 | mm | 0.073 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (5.495 mm) can differ a little from the printed one.
