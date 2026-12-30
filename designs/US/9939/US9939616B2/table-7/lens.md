# Miniature camera lens, 6 elements, 4.25 mm, f/2.2

- lens: US9939616B2/table-7
- source: US9939616B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.25
- f_number: 2.2
- half_field_deg: 40.809
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KOLEN CO., LTD. from the patent "Wide angle lens system and imaging
device having the same". It has 6 elements and 12 aspheric surfaces. The focal length is 4.25 mm at
f/2.2, with a half field of 40.809 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.15 behind surface 1, as printed in the patent.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Half field: 40.809 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7971 | 0.4253 | 1.546 / 56.093 | element 1, asphere |
| 2 | 2.2397 | 0.0468 | air | asphere |
| 3 | 2.8795 | 0.476 | 1.546 / 56.093 | element 2, asphere |
| 4 | -12.0462 | 0.03 | air | asphere |
| 5 | 6.8852 | 0.24 | 1.656 / 21.465 | element 3, asphere |
| 6 | 2.8074 | 0.4247 | air | asphere |
| 7 | -81.4710 | 0.3161 | 1.656 / 21.465 | element 4, asphere |
| 8 | -40.7907 | 0.3964 | air | asphere |
| 9 | 10.7644 | 0.6062 | 1.546 / 56.093 | element 5, asphere |
| 10 | 8.4433 | 0.2449 | air | asphere |
| 11 | 1.4261 | 0.7037 | 1.546 / 56.093 | element 6, asphere |
| 12 | 1.2019 | 0.33 | air | asphere |
| 13 | infinity | 0.21 | air |  |
| 14 | infinity | 0.7206 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.6607 | -5E-03 | -1.001E-01 | 6.777E-01 | -2.9453E+00 | 7.687E+00 | -1.24019E+01 | 1.20195E+01 | -6.3976E+00 | 1.4346E+00 |
| 2 | -4.1897 | -4.69E-02 | -2.877E-01 | 1.5227E+00 | -6.9627E+00 | 1.91005E+01 | -3.13647E+01 | 3.14144E+01 | -1.76611E+01 | 4.2133E+00 |
| 3 | -9.6686 | -1.74E-02 | -3.443E-01 | 1.7699E+00 | -7.2601E+00 | 1.83864E+01 | -2.78972E+01 | 2.59316E+01 | -1.37111E+01 | 3.115E+00 |
| 4 | 0 | -3.49E-02 | 4.77E-02 | -3.92E-01 | 1.6326E+00 | -3.8969E+00 | 5.7298E+00 | -5.2115E+00 | 2.7047E+00 | -6.19E-01 |
| 5 | 45.141 | -7.53E-02 | 1.424E-01 | -1.0429E+00 | 4.5955E+00 | -1.27638E+01 | 2.18099E+01 | -2.24795E+01 | 1.2865E+01 | -3.1503E+00 |
| 6 | -10.4125 | 2.66E-02 | -1.48E-02 | 1.655E-01 | -7.856E-01 | 2.1114E+00 | -3.5006E+00 | 3.506E+00 | -1.9134E+00 | 4.369E-01 |
| 7 | 0 | -3.74E-02 | -7.25E-02 | 6.2E-02 | 2.718E-01 | -7.91E-01 | 1.0537E+00 | -8.172E-01 | 3.526E-01 | -6.6E-02 |
| 8 | 0 | -2.6E-03 | -1.368E-01 | 1.425E-01 | -2.36E-02 | -5.26E-02 | 4.9E-02 | -1.97E-02 | 3.6E-03 | -2E-04 |
| 9 | 0 | 1.19E-01 | -1.303E-01 | 5.66E-02 | -2.15E-02 | 8.3E-03 | -1.4E-03 | -6E-04 | 3E-04 | -3.3502E-05 |
| 10 | 0 | -1.086E-01 | 2.958E-01 | -3.492E-01 | 2.301E-01 | -9.65E-02 | 2.63E-02 | -4.6E-03 | 5E-04 | -1.9665E-05 |
| 11 | -6.4363 | -1.467E-01 | 7.15E-02 | -1.37E-02 | -8.3E-03 | 5.7E-03 | -1.4E-03 | 2E-04 | -1.265E-05 | 3.4602E-07 |
| 12 | -3.6315 | -1.078E-01 | 5.34E-02 | -1.99E-02 | 4.9E-03 | -8E-04 | 1E-04 | -9.2792E-06 | 4.9286E-07 | -1.1614E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.25 | mm | 0.017 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Table 10 prints ImgH 7.494 or 7.486. That is the whole diagonal: the half is 3.75.
