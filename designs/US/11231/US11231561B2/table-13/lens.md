# Wide-angle lens, 8 elements, 1.561 mm, f/2

- lens: US11231561B2/table-13
- source: US11231561B2
- example: Table 13, in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.561
- f_number: 2
- half_field_deg: 99
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by MAXELL, LTD. from the patent "Imaging lens system and imaging device comprising
seven lenses of −−++−+− refractive powers". It has 8 elements and 12 aspheric surfaces. The focal
length is 1.561 mm at f/2, with a half field of 99 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.311 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 99.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.907 | 1 | 1.804 / 46.5 | element 1 |
| 2 | 4.399 | 2.475 | air |  |
| 3 | 15.517 | 1.25 | 1.545 / 56.2 | element 2, asphere |
| 4 | 1.868 | 1.702 | air | asphere |
| 5 | 40.237 | 2.536 | 1.661 / 20.4 | element 3, asphere |
| 6 | -6.709 | 0.622 | air | , asphere |
| 7 | infinity | 0.03 | air |  |
| 8 | infinity | 0.56 | air |  |
| 9 | -21.799 | 1.863 | 1.553 / 71.7 | element 4, asphere |
| 10 | -2.541 | 0.184 | air | asphere |
| 11 | 19.877 | 1.645 | 1.661 / 20.4 | element 5, asphere |
| 12 | 2.818 | 0.02 | 1.502 / 51 | element 6, asphere |
| 13 | 2.818 | 2.995 | 1.545 / 56.2 | element 7, asphere |
| 14 | -3.999 | 0.1 | air | asphere |
| 15 | -10.662 | 0.63 | 1.545 / 56.2 | element 8, asphere |
| 16 | -86.2 | 0.1 | air | asphere |
| 17 | infinity | 0.7 | 1.517 / 64.2 |  |
| 18 | infinity | 1.592 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | -3.193416E-03 | 9.554737E-05 | -1.084261E-06 | -1.62367E-08 | 0 | 0 |
| 4 | -0.5946923 | 1.097151E-03 | -1.140715E-03 | -2.692835E-06 | 0 | 0 | 0 |
| 5 | 0 | 5.392646E-03 | -2.12812E-04 | 1.109395E-04 | 0 | 0 | 0 |
| 6 | 0 | 8.431665E-03 | -1.865906E-03 | 1.096699E-03 | -1.324815E-04 | 0 | 0 |
| 9 | 0 | -8.000093E-03 | -7.418117E-04 | -3.789986E-04 | 0 | 0 | 0 |
| 10 | -0.007678857 | 5.197852E-03 | -4.33663E-04 | 4.24871E-05 | 0 | 0 | 0 |
| 11 | 0 | 2.699705E-03 | 2.101115E-04 | 0 | 0 | 0 | 0 |
| 12 | -0.1112244 | 7.904455E-03 | 2.555279E-04 | 6.614624E-05 | 0 | 0 | 0 |
| 13 | -0.1112244 | 1.090446E-02 | 2.555279E-04 | 6.614624E-05 | 0 | 0 | 0 |
| 14 | 0 | 2.373828E-02 | -4.431287E-03 | 6.352887E-04 | -3.096743E-05 | 0 | 0 |
| 15 | 0 | 1.150292E-02 | -2.334855E-03 | 5.901769E-05 | 0 | 0 | 0 |
| 16 | 0 | -1.317595E-02 | 4.00107E-03 | -9.673882E-04 | 9.604736E-05 | -3.354162E-06 | 1.175249E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.561 | mm | 0.00624 | printed | lens table of Table 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
