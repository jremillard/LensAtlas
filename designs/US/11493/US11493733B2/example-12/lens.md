# Camera lens, 8 elements, 3.95 mm, f/1.91

- lens: US11493733B2/example-12
- source: US11493733B2
- example: Example 12, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.01
- f_number: 1.91
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging lens assembly".
It has 8 elements and 16 aspheric surfaces. The focal length is 4.01 mm at f/1.91, with a half field
of 37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8255 | 0.6708 | 1.55 / 56.1 | element 1, asphere |
| 2 | 10.8819 | 0.119 | air | asphere |
| 3 | 7.1848 | 0.23 | 1.67 / 20.4 | element 2, asphere |
| 4 | 6.2945 | 0.04 | air | asphere |
| 5 | 5.5664 | 0.23 | 1.67 / 20.4 | element 3, asphere |
| 6 | 3.1164 | 0.2039 | air | asphere |
| 7 | 8.7232 | 0.4317 | 1.55 / 56.1 | element 4, asphere |
| 8 | -9.9208 | 0.1367 | air | asphere |
| 9 | -1245.08 | 0.2527 | 1.67 / 20.4 | element 5, asphere |
| 10 | 9.4497 | 0.1471 | air | asphere |
| 11 | -41.4692 | 0.3003 | 1.67 / 20.4 | element 6, asphere |
| 12 | -39.3965 | 0.1314 | air | asphere |
| 13 | 11.0956 | 0.502 | 1.55 / 56.1 | element 7, asphere |
| 14 | -1.8839 | 0.3301 | air | asphere |
| 15 | -3.4589 | 0.2965 | 1.54 / 55.7 | element 8, asphere |
| 16 | 1.5919 | 0.2375 | air | asphere |
| 17 | infinity | 0.11 | 1.52 / 64.2 |  |
| 18 | infinity | 0.4903 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.0956 | -8.78E-03 | -4.1E-04 | -1.852E-02 | 3.576E-02 | -5.223E-02 | 4.4359E-02 | -2.228E-02 | 5.453E-03 | -4.6E-04 |
| 2 | -11.0929 | -6.952E-02 | 3.52E-04 | 1.444E-01 | -2.8157E-01 | 2.9909E-01 | -2.1193E-01 | 1.0034E-01 | -2.89E-02 | 3.813E-03 |
| 3 | -7.9735 | -7.156E-02 | -5.24E-02 | 2.203E-01 | 2.3079E-01 | -1.6922E+00 | 3.2128E+00 | -3.2022E+00 | 1.7201E+00 | -3.9146E-01 |
| 4 | -0.6578 | 1.2647E-01 | -6.3588E-01 | 6.8617E-01 | 2.017E+00 | -9.362E+00 | 1.8107E+01 | -1.9851E+01 | 1.1998E+01 | -3.0527E+00 |
| 5 | -11.7402 | 1.6329E-01 | -6.5931E-01 | 6.9239E-01 | 1.2342E+00 | -6.2992E+00 | 1.2678E+01 | -1.4843E+01 | 9.8272E+00 | -2.7892E+00 |
| 6 | -3.2645 | 7.532E-03 | -7.88E-02 | -2.2407E-01 | 2.0425E+00 | -7.3765E+00 | 1.5633E+01 | -1.975E+01 | 1.3666E+01 | -3.93E+00 |
| 7 | 67.6218 | -8.543E-02 | 9.0485E-02 | -1.1515E+00 | 5.4765E+00 | -1.6458E+01 | 3.0955E+01 | -3.5423E+01 | 2.2474E+01 | -5.9752E+00 |
| 8 | 58.9919 | -1.3645E-01 | -6.27E-03 | -5.825E-02 | -4.2556E-01 | 1.7819E+00 | -3.2365E+00 | 3.3402E+00 | -1.8995E+00 | 4.7013E-01 |
| 9 | -99 | -2.0911E-01 | 1.2208E-01 | -1.2399E-01 | -6.4782E-01 | 2.264E+00 | -3.4882E+00 | 2.9632E+00 | -1.31E+00 | 2.1323E-01 |
| 10 | 40.1345 | -1.9488E-01 | 1.22E-01 | 2.9174E-01 | -1.5322E+00 | 3.1168E+00 | -3.6279E+00 | 2.4733E+00 | -9.2486E-01 | 1.4763E-01 |
| 11 | -99 | -1.3331E-01 | -1.5754E-01 | 1.1851E+00 | -3.0244E+00 | 4.3842E+00 | -3.8665E+00 | 2.0151E+00 | -5.6402E-01 | 6.5018E-02 |
| 12 | 1.2087 | -1.0292E-01 | -3.6002E-01 | 1.4172E+00 | -2.7378E+00 | 3.19E+00 | -2.3315E+00 | 1.0446E+00 | -2.608E-01 | 2.7657E-02 |
| 13 | 33.1875 | -3.95E-03 | -3.7505E-01 | 9.0541E-01 | -1.2989E+00 | 1.1596E+00 | -6.6754E-01 | 2.4059E-01 | -4.939E-02 | 4.461E-03 |
| 14 | -9.8945 | 2.0892E-02 | -9.318E-02 | 1.1467E-01 | -6.426E-02 | 7.393E-03 | 9.876E-03 | -5.23E-03 | 1.038E-03 | -7.6E-05 |
| 15 | -1.0356 | -2.5815E-01 | 2.3589E-01 | -1.8491E-01 | 1.2401E-01 | -5.379E-02 | 1.4225E-02 | -2.25E-03 | 1.96E-04 | -7.4E-06 |
| 16 | -12.57 | -1.4353E-01 | 1.146E-01 | -7.114E-02 | 3.1477E-02 | -9.71E-03 | 2.013E-03 | -2.7E-04 | 2.02E-05 | -6.7E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.01 | mm | 0.0581 | printed | Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. That makes the calculated focal length 1.2 %
  short (3.964 instead of 4.01 mm). With the usual indices of these plastics, 1.546 for 1.55 and
  1.666 for 1.67, it is 4.016 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
