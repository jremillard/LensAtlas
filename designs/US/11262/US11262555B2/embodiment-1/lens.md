# Miniature camera lens, 7 elements, 5.615 mm, f/1.6

- lens: US11262555B2/embodiment-1
- source: US11262555B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.615
- f_number: 1.6
- half_field_deg: 38.82
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 7 elements and 14 aspheric surfaces. The focal length is 5.615 mm at f/1.6, with a half field of
38.82 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.695 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.82 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.659 | 0.967 | 1.5444 / 55.82 | element 1, asphere |
| 2 | 12.799 | 0.06 | air | asphere |
| 3 | 3.452 | 0.25 | 1.67 / 19.39 | element 2, asphere |
| 4 | 2.603 | 0.787 | air | asphere |
| 5 | -307.003 | 0.32 | 1.67 / 19.39 | element 3, asphere |
| 6 | 11.419 | 0.048 | air | asphere |
| 7 | 15.802 | 0.788 | 1.5444 / 55.82 | element 4, asphere |
| 8 | -15.285 | 0.322 | air | asphere |
| 9 | 9.93 | 0.464 | 1.5801 / 34.49 | element 5, asphere |
| 10 | 7.762 | 0.26 | air | asphere |
| 11 | 2.307 | 0.548 | 1.5444 / 55.82 | element 6, asphere |
| 12 | 9.304 | 0.993 | air | asphere |
| 13 | -5.547 | 0.424 | 1.5359 / 54.54 | element 7, asphere |
| 14 | 3.719 | 0.323 | air | asphere |
| 15 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 16 | infinity | 0.39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.4380E-02 | -5.9022E-04 | 6.6007E-03 | -1.1584E-02 | 1.2145E-02 | -7.7666E-03 | 3.0973E-03 | -7.4662E-04 | 9.8697E-05 | -5.4126E-06 |
| 2 | -1.7952E+01 | -8.3972E-02 | 1.6142E-01 | -1.9927E-01 | 1.7096E-01 | -1.0096E-01 | 3.9975E-02 | -1.0092E-02 | 1.4641E-03 | -9.2625E-05 |
| 3 | -1.5701E+01 | -8.3965E-02 | 1.4821E-01 | -1.7031E-01 | 1.3795E-01 | -7.7507E-02 | 2.9330E-02 | -7.0859E-03 | 9.8528E-04 | -5.9718E-05 |
| 4 | -4.6211E+00 | -3.3501E-02 | 3.6411E-02 | -3.5014E-03 | -3.3946E-02 | 4.6060E-02 | -3.1029E-02 | 1.1930E-02 | -2.4924E-03 | 2.2093E-04 |
| 5 | -3.0000E+01 | -3.8985E-02 | -9.0311E-03 | 2.9748E-02 | -6.0982E-02 | 6.5758E-02 | -4.2657E-02 | 1.6414E-02 | -3.4409E-03 | 3.0405E-04 |
| 6 | -5.1310E-01 | -2.4804E-02 | -5.3620E-02 | 7.9546E-02 | -7.1811E-02 | 4.3544E-02 | -1.8124E-02 | 4.9454E-03 | -7.8288E-04 | 5.3980E-05 |
| 7 | 2.7617E+01 | 4.6410E-03 | -6.2347E-02 | 7.3953E-02 | -4.6582E-02 | 1.8212E-02 | -4.5112E-03 | 6.9133E-04 | -5.9964E-05 | 2.2544E-06 |
| 8 | 3.0000E+01 | -3.7395E-03 | -1.7880E-02 | 1.1234E-02 | -5.5286E-03 | 2.4813E-03 | -7.4738E-04 | 1.2596E-04 | -9.7906E-06 | 2.1495E-07 |
| 9 | 1.1739E+01 | -1.6298E-02 | 1.3173E-02 | -1.2662E-02 | 6.5501E-03 | -2.3810E-03 | 5.8929E-04 | -9.1162E-05 | 7.7813E-06 | -2.7570E-07 |
| 10 | 6.2901E+00 | -9.3511E-02 | 5.3368E-02 | -2.2899E-02 | 7.1833E-03 | -1.7813E-03 | 3.3565E-04 | -4.2043E-05 | 2.9811E-06 | -8.9296E-08 |
| 11 | -3.3332E+00 | -1.5821E-02 | 3.9499E-03 | -5.8262E-03 | 2.2034E-03 | -4.3443E-04 | 4.7478E-05 | -2.5256E-06 | 3.5239E-08 | 1.0778E-09 |
| 12 | 1.9098E+00 | 6.7522E-02 | -3.7827E-02 | 9.0780E-03 | -1.2958E-03 | 1.0526E-04 | -3.0620E-06 | -2.0489E-07 | 1.9545E-08 | -4.6218E-10 |
| 13 | -1.8896E+01 | -5.1994E-02 | 1.5675E-02 | -3.3260E-03 | 5.7903E-04 | -7.1287E-05 | 5.6702E-06 | -2.7528E-07 | 7.4026E-09 | -8.4329E-11 |
| 14 | -1.4089E+01 | -3.0745E-02 | 7.9389E-03 | -1.6758E-03 | 2.3649E-04 | -2.1014E-05 | 1.0941E-06 | -2.7338E-08 | 6.1593E-11 | 6.9761E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.615 | mm | 0.0225 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Some aspheric terms were missing or misread in the file. All are now those of the patent.
