# Miniature camera lens, 6 elements, 4.2593 mm, f/2.2

- lens: US9939616B2/table-5
- source: US9939616B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.2593
- f_number: 2.2
- half_field_deg: 40.7665
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KOLEN CO., LTD. from the patent "Wide angle lens system and imaging
device having the same". It has 6 elements and 12 aspheric surfaces. The focal length is 4.2593 mm
at f/2.2, with a half field of 40.7665 degrees.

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
- Half field: 40.7665 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7886 | 0.4076 | 1.546 / 56.093 | element 1, asphere |
| 2 | 2.2875 | 0.0506 | air | asphere |
| 3 | 2.9812 | 0.4535 | 1.546 / 56.093 | element 2, asphere |
| 4 | -12.0753 | 0.03 | air | asphere |
| 5 | 6.8711 | 0.24 | 1.656 / 21.465 | element 3, asphere |
| 6 | 2.8029 | 0.4486 | air | asphere |
| 7 | -56.3000 | 0.299 | 1.656 / 21.465 | element 4, asphere |
| 8 | -32.4897 | 0.4 | air | asphere |
| 9 | 10.7498 | 0.6067 | 1.546 / 56.093 | element 5, asphere |
| 10 | 8.3894 | 0.2655 | air | asphere |
| 11 | 1.4130 | 0.7085 | 1.546 / 56.093 | element 6, asphere |
| 12 | 1.1835 | 0.33 | air | asphere |
| 13 | infinity | 0.21 | air |  |
| 14 | infinity | 0.718 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.6685 | -7.6E-03 | -6.25E-02 | 4.081E-01 | -1.8271E+00 | 4.7926E+00 | -7.7225E+00 | 7.4231E+00 | -3.8931E+00 | 8.552E-01 |
| 2 | -4.2065 | -4.72E-02 | -2.742E-01 | 1.3839E+00 | -5.9644E+00 | 1.55061E+01 | -2.43788E+01 | 2.38524E+01 | -1.33885E+01 | 3.24E+00 |
| 3 | -9.6158 | -2.33E-02 | -3.056E-01 | 1.5292E+00 | -6.0383E+00 | 1.46632E+01 | -2.13E+01 | 1.92681E+01 | -1.01947E+01 | 2.3773E+00 |
| 4 | 0 | -3.07E-02 | -1.49E-02 | 5.48E-02 | -2.267E-01 | 7.811E-01 | -1.528E+00 | 1.6602E+00 | -9.755E-01 | 2.413E-01 |
| 5 | 45.1637 | -6.93E-02 | 7.86E-02 | -6.452E-01 | 3.0636E+00 | -9.1504E+00 | 1.65685E+01 | -1.7881E+01 | 1.06005E+01 | -2.6648E+00 |
| 6 | -10.4324 | 3.02E-02 | -3.21E-02 | 2.207E-01 | -9.162E-01 | 2.3055E+00 | -3.6528E+00 | 3.5581E+00 | -1.9205E+00 | 4.398E-01 |
| 7 | 0 | -3.61E-02 | -6.14E-02 | -4.79E-02 | 6.33E-01 | -1.4454E+00 | 1.7584E+00 | -1.2628E+00 | 5.051E-01 | -8.76E-02 |
| 8 | 0 | 8E-04 | -1.448E-01 | 1.413E-01 | 1.51E-02 | -1.284E-01 | 1.192E-01 | -5.46E-02 | 1.26E-02 | -1.2E-03 |
| 9 | 0 | 1.156E-01 | -1.309E-01 | 6.88E-02 | -3.64E-02 | 1.73E-02 | -4.5E-03 | 6.1321E-05 | 2E-04 | -2.9723E-05 |
| 10 | 0 | -1.132E-01 | 2.919E-01 | -3.358E-01 | 2.17E-01 | -8.95E-02 | 2.41E-02 | -4.1E-03 | 4E-04 | -1.7585E-05 |
| 11 | -6.4679 | -1.468E-01 | 7.15E-02 | -1.37E-02 | -8.3E-03 | 5.7E-03 | -1.4E-03 | 2E-04 | -1.265E-05 | 3.4602E-07 |
| 12 | -3.6389 | -1.096E-01 | 5.69E-02 | -2.23E-02 | 5.8E-03 | -1.1E-03 | 1E-04 | -1.2326E-05 | 6.3599E-07 | -1.4391E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2593 | mm | 0.017 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Table 10 prints ImgH 7.494 or 7.486. That is the whole diagonal: the half is 3.75.
