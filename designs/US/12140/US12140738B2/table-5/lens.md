# Camera lens, 7 elements, 4.8973 mm

- lens: US12140738B2/table-5
- source: US12140738B2
- example: Table 5, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.8973
- f_number: 2.1849
- half_field_deg: 38.282
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 7 elements and 3 aspheric surfaces. The focal length is 4.8973 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.282 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.800182348 | 0.69 | 1.546 / 56.114 | element 1, asphere |
| 2 | 7.047112829 | 0.025 | air | asphere |
| 3 | 4.18239827 | 0.299 | 1.667 / 20.353 | element 2, asphere |
| 4 | 2.767121852 | 0.318 | air | stop, conic |
| 5 | -25.27679923 | 0.476 | 1.546 / 56.114 | element 3 |
| 6 | -7.187216894 | 0.104 | air |  |
| 7 | -15.49682442 | 0.341 | 1.644 / 23.517 | element 4 |
| 8 | -30.86072908 | 0.513 | air |  |
| 9 | -6.857286908 | 0.565 | 1.546 / 56.114 | element 5 |
| 10 | -1.831639777 | 0.26 | air |  |
| 11 | -2.149049224 | 0.42 | 1.644 / 23.517 | element 6 |
| 12 | -1.906515498 | 0.05 | air |  |
| 13 | -4.585826603 | 0.664 | 1.546 / 56.114 | element 7 |
| 14 | 2.019126811 | 0.5 | air |  |
| 15 | infinity | 0.21 | 1.518 / 64.197 |  |
| 16 | infinity | 0.365 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.8348893219 | 2.159668853E-02 | 9.16230379E-04 | 1.281779027E-02 | -2.472175404E-02 | 2.906087073E-02 | -1.936683615E-02 | 6.668348318E-03 |
| 2 | 1 | -2.162502369E-01 | 6.530016186E-01 | -1.256765963E+00 | 1.670083086E+00 | -1.493158008E+00 | 8.387919174E-01 | -2.631847383E-01 |
| 3 | 0.08324546069 | -2.238282956E-01 | 6.271057293E-01 | -1.203056295E+00 | 1.708201275E+00 | -1.685204949E+00 | 1.064473703E+00 | -3.751304867E-01 |
| 4 | 0.2784010765 | -4.946232303E-02 | 1.223782668E-01 | -2.589772747E-01 | 5.841342422E-01 | -8.499323375E-01 | 6.676838046E-01 | -2.014828632E-01 |
| 5 | 0 | -4.272133176E-02 | -1.390226974E-02 | 6.146219493E-02 | -1.928848817E-01 | 2.784431256E-01 | -2.356105469E-01 | 1.194168622E-01 |
| 6 | 0 | -1.636253413E-01 | 1.176245364E-01 | -6.382501691E-02 | -6.745914781E-02 | 1.149364044E-01 | -7.100738281E-02 | 2.03055125E-02 |
| 7 | 0.9996700524 | -2.394259852E-01 | 1.063552773E-01 | 1.568638429E-02 | -1.439143431E-01 | 1.318339566E-01 | -7.966478866E-02 | 4.614752488E-02 |
| 8 | -42.12451202 | -1.264185836E-01 | 9.380537531E-03 | 6.720613224E-02 | -1.675196766E-01 | 1.558471533E-01 | -8.647544529E-02 | 2.765561791E-02 |
| 9 | -25.51598546 | -2.802914917E-02 | -6.345703936E-02 | 9.636089447E-02 | -8.895392895E-02 | 5.417025337E-02 | -2.312893143E-02 | 5.748052006E-03 |
| 10 | -1.380050231 | -2.289439415E-02 | 1.766325681E-02 | 4.752470027E-03 | -6.700691987E-03 | 2.199551081E-03 | -3.012032216E-04 | 1.427604809E-05 |
| 11 | 0.01239854395 | -9.18140918E-02 | 1.771676852E-01 | -1.276170785E-01 | 4.687564221E-02 | -9.158691188E-03 | 8.733816492E-04 | -2.528475688E-05 |
| 12 | -0.8717074058 | -1.065697269E-02 | 6.24472313E-02 | -5.327141246E-02 | 2.221427886E-02 | -5.399450322E-03 | 8.070873894E-04 | -6.976601405E-05 |
| 13 | -3.858367388 | -6.300571885E-02 | -6.348130303E-03 | 1.484427126E-02 | -4.816059656E-03 | 7.798552636E-04 | -7.125434399E-05 | 3.525950119E-06 |
| 14 | -1.282860905 | -1.392208543E-01 | 5.89523286E-02 | -2.010741762E-02 | 5.088964964E-03 | -9.167201378E-04 | 1.120976124E-04 | -8.778075885E-06 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -1.101332165E-03 | 0 |
| 2 | 3.452483374E-02 | 0 |
| 3 | 5.494099336E-02 | 0 |
| 4 | -6.037106651E-04 | 0 |
| 5 | -2.598677195E-02 | 0 |
| 6 | -2.191395451E-03 | 0 |
| 7 | -1.358233491E-02 | 0 |
| 8 | -3.695362033E-03 | 0 |
| 9 | -5.795728735E-04 | 0 |
| 10 | 1.169209694E-07 | 0 |
| 11 | -8.346022902E-07 | 0 |
| 12 | 2.627437575E-06 | 0 |
| 13 | -7.400418018E-08 | -7.785013048E-09 |
| 14 | 3.958155978E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.8973 | mm | 0.0196 | printed | text of the example in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints A10 of surface 9 as 8.89539289456748E-02. With -0.0889539 the image of a point
  is about 54.3 um wide per mm of focal length in place of more than 200, so the printed number is a
  misprint. The table has the corrected number.
