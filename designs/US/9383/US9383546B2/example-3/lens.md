# Miniature camera lens, 6 elements, 4.082 mm, f/2.05

- lens: US9383546B2/example-3
- source: US9383546B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.082
- f_number: 2.05
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
4.082 mm at f/2.05, with a half field of 37.3 degrees.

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
- Half field: 37.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.125 | air | stop |
| 2 | 1.70495 | 0.633 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -41.79102 | 0.053 | air | asphere |
| 4 | 16.24472 | 0.276 | 1.6335 / 23.62 | element 2, asphere |
| 5 | 2.86939 | 0.443 | air | asphere |
| 6 | 25.43996 | 0.385 | 1.54488 / 54.87 | element 3, asphere |
| 7 | 19.48349 | 0.357 | air | asphere |
| 8 | -26.12783 | 0.422 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.42427 | 0.084 | air | asphere |
| 10 | -1.85235 | 0.308 | 1.6335 / 23.62 | element 5, asphere |
| 11 | -2.02099 | 0.416 | air | asphere |
| 12 | -12.37863 | 0.269 | 1.54488 / 54.87 | element 6, asphere |
| 13 | 1.50529 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.535 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0983915 | -9.4743876E-02 | 5.3507982E-01 | -2.0986869E+00 | 6.2562939E+00 | -1.1866103E+01 | 6.7922933E+00 | 1.9126692E+01 |
| 3 | -5039.1661 | -9.7875334E-02 | -5.721108E-01 | 2.4294185E+00 | -4.3750266E+00 | 6.1950939E+00 | -2.8369145E+00 | -1.9581678E+01 |
| 4 | -50.281837 | -1.9386444E-01 | 3.4280935E-02 | 2.3706199E-01 | 1.2799079E+00 | -2.4542258E+00 | 1.4604672E+00 | -2.2878778E+00 |
| 5 | -8.3603136 | -9.617423E-02 | 2.4377297E-01 | -2.5175456E-01 | 1.6962418E+00 | -5.8622835E+00 | 1.2206685E+01 | -2.0290877E+01 |
| 6 | 562.73879 | -3.7493928E-01 | 2.7197586E+00 | -2.008497E+01 | 8.0971152E+01 | -1.8471686E+02 | 2.1073729E+02 | -6.6763807E+00 |
| 7 | 268.39302 | -4.0465294E-01 | 1.3323189E+00 | -4.6634096E+00 | 9.3187837E+00 | -3.8651267E+00 | -3.2911393E+01 | 8.664054E+01 |
| 8 | -2847.8 | -1.3110522E-01 | 2.8415608E-01 | -3.3117678E-01 | -4.881471E-01 | 1.7689097E+00 | -1.1333786E+00 | -1.2753565E+00 |
| 9 | -0.43461329 | -5.7876392E-02 | 9.2356373E-01 | -1.7025709E+00 | 4.556725E-01 | 3.3870799E+00 | -5.3574139E+00 | 3.2378759E+00 |
| 10 | -4.0088412 | -6.4348075E-03 | 2.725264E-01 | -1.208079E-01 | -2.8303202E-01 | 1.750922E-01 | 3.44367E-02 | 9.1633374E-02 |
| 11 | -0.925801377 | 1.5129119E-01 | 5.6380927E-03 | -6.9381396E-02 | -9.1430574E-02 | 1.1961615E-01 | -2.5127579E-02 | 3.286793E-04 |
| 12 | -7.7102199 | -2.1617724E-01 | 9.3406961E-02 | 2.2154801E-02 | -1.4403469E-02 | 9.1714327E-05 | 6.8117064E-03 | -5.4616518E-03 |
| 13 | -7.0302011 | -2.180152E-01 | 1.7745954E-01 | -5.1291869E-02 | -1.9670585E-03 | 4.5286869E-03 | -1.9750939E-03 | 9.9380673E-04 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | -3.9576743E+01 | 1.7665987E+01 | 2.2614171E+01 | -3.0956298E+01 | 1.3443419E+01 | -1.8923751E+00 |
| 3 | 5.2320295E+01 | -5.4535158E+01 | 1.8135763E+01 | 1.1589457E+01 | -1.1520359E+01 | 2.7727422E+00 |
| 4 | 5.3588767E-01 | 8.4158465E+00 | -9.5090281E+00 | -1.6366764E+00 | 6.5037704E+00 | -2.3888715E+00 |
| 5 | 3.4207774E+01 | -5.5742422E+01 | 6.9166252E+01 | -5.5431292E+01 | 2.511834E+01 | -4.8818287E+00 |
| 6 | -2.7679444E+02 | 2.3111058E+02 | 1.46374E+02 | -3.6012161E+02 | 2.2767841E+02 | -5.1022668E+01 |
| 7 | -7.695154E+01 | -3.4731643E+01 | 1.4122869E+02 | -1.3297256E+02 | 5.7675657E+01 | -9.9248838E+00 |
| 8 | 1.3473508E+00 | 4.0403068E-01 | -3.3238531E-01 | -5.5862115E-01 | 4.6133852E-01 | -9.5522795E-02 |
| 9 | -1.9696607E+00 | 2.5438899E+00 | -1.3196983E+00 | -5.1809987E-01 | 6.5830195E-01 | -1.5533143E-01 |
| 10 | -1.7355846E-01 | 8.4150063E-02 | -1.9623841E-02 | 8.9620851E-03 | -4.3928411E-03 | 7.3181774E-04 |
| 11 | -6.2740261E-03 | -2.4544921E-06 | 1.814759E-03 | 7.3385721E-06 | -2.8644692E-04 | 5.1848889E-05 |
| 12 | 1.4798788E-03 | 4.9590113E-05 | -2.1244749E-04 | 1.0579592E-04 | -2.4784222E-05 | 2.2397676E-06 |
| 13 | -3.1856932E-04 | -3.3990686E-05 | 7.7240037E-05 | -3.1336302E-05 | 5.8773668E-06 | -4.4311094E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.082 | mm | 0.0163 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.074 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
