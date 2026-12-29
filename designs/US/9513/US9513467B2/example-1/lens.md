# Miniature camera lens, 5 elements, 4.048 mm

- lens: US9513467B2/example-1
- source: US9513467B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.048
- f_number: 2.04
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
4.048 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop |
| 2 | 1.68882 | 0.753 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -469.14531 | 0.075 | air | asphere |
| 4 | -68.53889 | 0.36 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 3.91876 | 0.385 | air | asphere |
| 6 | 4.66774 | 0.48 | 1.54488 / 54.87 | element 3, asphere |
| 7 | 9.50695 | 0.425 | air | asphere |
| 8 | -4.3871 | 0.421 | 1.63351 / 23.63 | element 4, asphere |
| 9 | -4.69773 | 0.112 | air | asphere |
| 10 | 1.34963 | 0.554 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 0.99224 | 0.583 | air | asphere |
| 12 | infinity | 0.25 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.364 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -17.617652 | 5.47447E-02 | -5.9377163E-01 | 1.0041325E+01 | -5.6165001E+01 | 1.7912177E+02 | -3.4276737E+02 | 3.5663726E+02 |
| 3 | 96.516247 | 2.4925745E-02 | -2.6523618E-01 | 5.7875259E-01 | -8.6923694E-01 | 1.0385757E+00 | -2.3546619E+00 | 3.7768431E+00 |
| 4 | -2.000009 | 4.2732603E-03 | -1.3754838E-01 | 3.5304565E-01 | -4.5775303E-01 | 1.5726993E-01 | 6.4559779E-02 | 1.561224E+00 |
| 5 | -1.048686132 | 3.4198334E-02 | -2.0939388E-01 | 8.3542775E-01 | -1.7507871E+00 | 1.5136763E+00 | 2.2643547E+00 | -4.0144184E+00 |
| 6 | -151.62912 | -7.3351663E-02 | 7.2570993E-01 | -2.0211678E+00 | 2.6113106E+00 | -1.9572097E+00 | 1.3883165E+00 | -1.1573284E+00 |
| 7 | -0.3373268 | 8.7275007E-02 | -1.0999753E-01 | 6.8631695E-02 | -1.6680023E-01 | -2.8107764E-01 | 6.8153032E-01 | 2.2480541E-02 |
| 8 | -68.863443 | 7.3347958E-02 | 4.2003686E-01 | -6.989221E-01 | 7.2438492E-01 | -6.6684552E-01 | -4.1350421E-02 | 5.3034575E-01 |
| 9 | -12.82484 | 7.1701889E-02 | -4.5523855E-01 | 2.4549216E+00 | -4.4609449E+00 | 4.0266189E+00 | -1.7480813E+00 | -1.5432836E-01 |
| 10 | -50.903636 | 4.7396724E-01 | -5.3054363E-01 | -3.4546338E-01 | 6.8887468E-01 | -7.3567511E-02 | -4.814175E-01 | 3.9170975E-01 |
| 11 | -3.9912659 | 1.8156894E-01 | -1.2870701E+00 | 3.2019363E+00 | -4.9074616E+00 | 4.5287792E+00 | -2.2108812E+00 | 1.8588249E-01 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | -1.1521896E+02 | -4.842772E+01 | -2.5384589E+02 | 7.1111339E+02 | -7.1706233E+02 | 3.4253913E+02 | -6.5312938E+01 |
| 3 | -1.2705325E+00 | -2.454812E+00 | -5.8269429E-01 | 5.7043894E+00 | -3.8161961E+00 | -1.5828632E-01 | 5.4705875E-01 |
| 4 | -4.5074759E+00 | 4.1967649E+00 | -6.3034744E-01 | -5.2674947E-01 | -8.3477407E-01 | 1.0669357E+00 | -3.1516693E-01 |
| 5 | -6.5299707E+00 | 2.0094792E+01 | -1.5519743E+01 | -2.2809819E-01 | 5.4425263E+00 | -1.8060899E+00 | -3.8050295E-02 |
| 6 | -3.8325696E-01 | 2.5399998E+00 | -2.0907294E+00 | -7.5266131E-01 | 2.0695625E+00 | -1.0792188E+00 | 1.6366749E-01 |
| 7 | -7.0651015E-01 | 2.5808755E-01 | 2.6585778E-01 | -9.8580788E-02 | -1.6127103E-01 | 1.3468449E-01 | -3.2032601E-02 |
| 8 | -1.42477E-01 | -1.8119421E-01 | 3.7160561E-03 | 1.1830339E-01 | -4.8380689E-02 | -4.2420613E-03 | 4.3419229E-03 |
| 9 | 3.7742231E-01 | 2.6786348E-01 | -4.1942292E-01 | 9.6762815E-02 | 7.4484911E-02 | -4.4156844E-02 | 6.7322824E-03 |
| 10 | -1.1177914E-01 | -4.8850161E-03 | 1.6760022E-02 | -7.8244145E-03 | 1.1921957E-03 | 2.6953153E-04 | -7.8239632E-05 |
| 11 | 3.747669E-01 | -1.8833753E-01 | 3.6695665E-02 | -9.333662E-03 | 5.6310725E-03 | -1.6409976E-03 | 1.641798E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.048 | mm | 0.0162 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.112 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Surface 1: the program had read the number of the example and the focal length as its radius and
  thickness. The patent prints a plane stop with the distance -0.15.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
