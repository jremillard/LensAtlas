# Camera lens, 6 elements, 1.34 mm

- lens: US8902516B2/example-4
- source: US8902516B2
- example: Example 4, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.34
- f_number: not given
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 6 aspheric surfaces. The focal length is 1.34 mm, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.20158 behind surface 6, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.0756 | 1.1 | 1.7725 / 49.6 | element 1 |
| 2 | 4.3584 | 2.30398 | air |  |
| 3 | -15.6992 | 1.04 | 1.5339 / 55.9 | element 2, asphere |
| 4 | 2.006 | 1.08063 | air | asphere |
| 5 | 3.2644 | 2.7 | 1.6336 / 23.6 | element 3, asphere |
| 6 | 8.4153 | 0.40316 | air | asphere |
| 7 | infinity | 0.3 | air | stop |
| 8 | 7.1573 | 2.65027 | 1.755 / 52.3 | element 4 |
| 9 | -3.1856 | 0.2 | air |  |
| 10 | -4.6223 | 0.8 | 1.9229 / 18.9 | element 5 |
| 11 | infinity | 0.15 | air |  |
| 12 | 5.9317 | 2.77086 | 1.5339 / 55.9 | element 6, asphere |
| 13 | -2.2494 | 2 | air | asphere |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.40576 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 3.6895301E-02 | -1.4449016E-03 | -1.3354851E-03 | -2.85187E-04 | -2.7726578E-05 | 4.5133875E-06 | 3.1374421E-06 |
| 4 | 0 | 7.7675871E-02 | -2.9136598E-02 | 2.1938476E-02 | 9.1478855E-03 | 1.1811636E-04 | -1.2177217E-03 | -7.0163676E-04 |
| 5 | 0 | -2.0367848E-03 | 2.3021351E-02 | 2.1014123E-03 | 1.22199E-03 | 4.029401E-04 | -2.7115641E-04 | -2.0895292E-04 |
| 6 | 0 | -7.879397E-04 | 1.943505E-02 | 1.4064488E-02 | -2.1148269E-02 | 1.0446959E-02 | 2.0710501E-02 | 7.9811269E-04 |
| 12 | 0 | 2.922155E-03 | -8.5080988E-03 | 4.7569663E-04 | 4.5410782E-04 | 6.7070206E-05 | -1.2792171E-05 | -9.778732E-06 |
| 13 | 0 | -5.8373348E-04 | 1.4832616E-02 | -2.1607847E-03 | -8.6217115E-04 | 1.5584293E-05 | 9.4896238E-05 | 3.2885312E-05 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 1.015435E-06 | 2.2036498E-07 | 2.4393833E-08 | -7.3179872E-09 | -4.9529704E-09 | -1.7019372E-09 | -3.4229484E-10 |
| 4 | -2.7283138E-04 | -7.3690478E-05 | -5.98313E-06 | 8.6992637E-06 | 7.3623911E-06 | 3.5841558E-06 | 1.1625686E-06 |
| 5 | -1.9954111E-05 | 4.4404918E-05 | 2.548599E-05 | 4.4349811E-06 | -3.39029E-06 | -3.4987623E-06 | -1.6586718E-06 |
| 6 | -1.802098E-02 | -1.6895939E-02 | 1.3201353E-02 | -1.823069E-02 | 8.2673021E-02 | -7.3621193E-02 | -3.2762814E-02 |
| 12 | -2.7853207E-06 | -3.2192727E-07 | 1.2133844E-07 | 5.2184545E-08 | 1.0114388E-08 | 1.1623336E-09 | 2.427712E-09 |
| 13 | 4.510154E-06 | -2.489869E-06 | -1.8000828E-06 | -6.058471E-07 | -5.5874525E-08 | 8.092221E-08 | 6.9046519E-08 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -1.3956764E-12 | 4.6113029E-11 | 9.3019279E-12 | -1.9893847E-12 |
| 4 | 9.1745066E-08 | -1.665395E-07 | -1.1109243E-07 | 1.2617392E-08 |
| 5 | -1.7041461E-07 | 3.1774786E-07 | 2.5542954E-07 | -7.982727E-08 |
| 6 | 1.2032052E-01 | -1.1043471E-01 | 4.0509447E-02 | -2.7771419E-03 |
| 12 | 4.089623E-09 | 1.6525616E-09 | -1.4312864E-09 | -9.7207514E-11 |
| 13 | -2.0734752E-08 | 1.0937383E-08 | -5.8611431E-09 | 7.9706782E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.34 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| f_element1 | focal length of element 1 in air |  | -7.43 | mm | 0.0594 | printed | lens table of Example 4 in text.md |
| f_element2 | focal length of element 2 in air |  | -3.26 | mm | 0.0261 | printed | lens table of Example 4 in text.md |
| f_element5 | focal length of element 5 in air |  | -5.01 | mm | 0.0401 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.7 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
