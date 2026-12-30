# Miniature camera lens, 5 elements, 6.14 mm, f/2.58

- lens: US10120164B2/example-8
- source: US10120164B2
- example: Example 8, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.14
- f_number: 2.58
- half_field_deg: 21.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Imaging lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 6.14 mm at f/2.58, with a half field
of 21.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.07195 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5214 | 1.0114 | 1.54 / 56.1 | element 1, asphere |
| 2 | -6.2206 | 0.1439 | air | asphere |
| 3 | -6.9809 | 0.2396 | 1.64 / 23.5 | element 2, asphere |
| 4 | 2.2899 | 0.8158 | air | asphere |
| 5 | -22.8673 | 0.3946 | 1.64 / 23.5 | element 3, asphere |
| 6 | -2.9618 | 0.054 | air | asphere |
| 7 | -1.9916 | 0.25 | 1.54 / 56.1 | element 4, asphere |
| 8 | -7.723 | 1.1531 | air | asphere |
| 9 | 19.587 | 0.4655 | 1.54 / 56.1 | element 5, asphere |
| 10 | 6.4907 | 0.8174 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 |  |
| 12 | infinity | 0.1447 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.4236 | 1.2767E-02 | -2.3653E-04 | 7.9518E-03 | -9.5931E-03 | 3.9743E-03 | 4.6827E-04 | -1.0696E-03 |
| 2 | 0.107 | 1.6509E-02 | 4.1558E-02 | -8.0037E-02 | 7.2043E-02 | -4.0839E-02 | 1.1523E-02 | -9.8256E-04 |
| 3 | 46.6397 | -1.854E-03 | 3.1971E-01 | -9.1234E-01 | 2.1888E+00 | -3.3685E+00 | 2.846E+00 | -9.7708E-01 |
| 4 | -13.1682 | 1.2686E-01 | 1.9752E-01 | -7.5622E-01 | 2.7975E+00 | -5.5681E+00 | 5.9202E+00 | -2.421E+00 |
| 5 | -79.3058 | -1.3817E-01 | 2.0778E-02 | 3.7619E-02 | 1.8737E-02 | -2.4176E-01 | 4.9324E-01 | -2.4214E-01 |
| 6 | -0.8715 | 3.9543E-02 | -6.0526E-01 | 1.4393E+00 | -2.0188E+00 | 1.5047E+00 | -4.0127E-01 | -1.5379E-02 |
| 7 | -22.8867 | 3.3104E-02 | -5.1418E-01 | 1.2056E+00 | -1.6499E+00 | 1.1188E+00 | -1.9034E-01 | -7.6883E-02 |
| 8 | 37.321 | 2.0573E-01 | -4.192E-01 | 7.0106E-01 | -8.1395E-01 | 6.023E-01 | -2.4965E-01 | 4.4588E-02 |
| 9 | 50 | -5.2572E-02 | -2.8595E-02 | 3.7965E-02 | -2.0784E-02 | 7.1057E-03 | -1.4328E-03 | 1.289E-04 |
| 10 | 9.958 | -6.8106E-02 | -1.5314E-02 | 1.7615E-02 | -8.2337E-03 | 2.1632E-03 | -3.1129E-04 | 1.7622E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.14 | mm | 0.2 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 6.298 mm and the patent prints 6.14. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
- The F-number was added in the second check from the text of the patent.
