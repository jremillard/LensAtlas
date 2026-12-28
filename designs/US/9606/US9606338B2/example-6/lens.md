# Wide-angle lens, 7 elements, 6.61 mm, f/1.87

- lens: US9606338B2/example-6
- source: US9606338B2
- example: Example 6, TABLE-US-00016 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.61
- f_number: 1.87
- half_field_deg: 45.03
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has
7 elements and 7 aspheric surfaces. The focal length is 6.61 mm at f/1.87, with a half field of
45.03 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.03 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -47.1476 | 0.5 | 1.851348 / 40.1 | element 1, asphere |
| 2 | 7.7517 | 3.1 | air | asphere |
| 3 | 18.3558 | 2.25 | 2.001784 / 19.32 | element 2, asphere |
| 4 | 70.4082 | 18.42 | air | asphere |
| 5 | infinity | 1.1 | air | stop |
| 6 | 9.4284 | 3.4 | 1.743198 / 49.29 | element 3, asphere |
| 7 | 4126.6928 | 0.1 | air | asphere |
| 8 | 12.3379 | 2.41 | 1.592824 / 68.63 | element 4 |
| 9 | -36.1448 | 0.5 | 1.72825 / 28.46 | element 5 |
| 10 | 6.7486 | 1.4 | air |  |
| 11 | 2030.0411 | 1.75 | 1.496999 / 81.54 | element 6 |
| 12 | -15.9804 | 6.51 | air |  |
| 13 | 33.7342 | 2.6 | 1.568672 / 58.5 | element 7, asphere |
| 14 | -25.5766 | 5.59 | air |  |
| 15 | infinity | 1.17 | 1.516798 / 64.2 |  |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.924134 | 1.610545E-03 | -7.343415E-04 | 4.059124E-04 | -1.4122E-04 | 2.623768E-05 | -3.673165E-06 | 7.842583E-07 |
| 2 | -0.7528846 | 1.528807E-03 | -7.126324E-04 | 6.33977E-06 | 2.84155E-04 | -2.061994E-04 | 7.045707E-05 | -1.275312E-05 |
| 3 | -0.0025015 | -2.982543E-04 | -5.904399E-05 | 1.58094E-06 | 8.657411E-07 | 1.120217E-07 | 9.544136E-09 | 4.596981E-10 |
| 4 | 0.976559 | -2.361609E-04 | -5.749258E-05 | -2.071469E-07 | 6.256621E-07 | 6.328048E-08 | 3.082962E-09 | 3.24205E-12 |
| 6 | 0.174877 | -6.064703E-04 | 1.234909E-03 | -1.513031E-03 | 9.302951E-04 | -2.559466E-04 | -1.527575E-05 | 2.727276E-05 |
| 7 | -1 | -5.781919E-04 | 1.039169E-03 | -7.860474E-04 | 3.421635E-04 | -2.847495E-05 | -3.65604E-05 | 1.379423E-05 |
| 13 | 0.309447 | -1.180464E-04 | -6.178139E-05 | -6.032014E-05 | 7.043724E-05 | -3.119859E-05 | 6.705821E-06 | -8.456154E-07 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -1.248405E-07 | 6.88211E-09 | -5.566133E-10 | 1.714667E-10 | 5.787935E-12 | -4.787464E-12 | 3.582876E-13 |
| 2 | 1.045405E-06 | -4.53305E-08 | 3.227122E-08 | -8.579495E-09 | 3.812982E-10 | 5.59775E-11 | 1.663717E-11 |
| 3 | -2.383329E-11 | -1.053977E-11 | -1.859614E-12 | -2.588339E-13 | -3.140026E-14 | -3.319609E-15 | -3.148581E-16 |
| 4 | -1.632999E-11 | -2.519759E-12 | -4.254847E-13 | -9.681394E-14 | -2.154066E-14 | -4.16486E-15 | -6.825239E-16 |
| 6 | -4.451779E-06 | -6.790781E-07 | 1.949397E-07 | 2.206226E-08 | -6.759818E-09 | -7.614188E-10 | 2.095342E-10 |
| 7 | -4.397152E-07 | -7.150067E-07 | 1.512619E-07 | -1.747963E-09 | -5.085293E-09 | 1.328168E-09 | -1.578839E-10 |
| 13 | 1.154652E-07 | -1.321571E-08 | -3.260339E-09 | 1.85081E-09 | -3.320542E-10 | 3.394329E-12 | 6.641412E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 1 | -2.863597E-14 | 7.362456E-15 | -7.440398E-16 | 2.397897E-17 |
| 2 | -5.406059E-12 | 3.988973E-13 | 2.324422E-15 | -8.864129E-16 |
| 3 | -1.821854E-17 | 9.514304E-19 | 7.146419E-19 | 2.248301E-19 |
| 4 | -8.854373E-17 | -6.698613E-18 | 7.10841E-19 | 4.973605E-19 |
| 6 | 2.58381E-11 | -9.982752E-12 | 9.47254E-13 | -3.056177E-14 |
| 7 | 1.091304E-11 | -2.54641E-12 | 4.988943E-13 | -3.049593E-14 |
| 13 | -4.042315E-13 | -1.019033E-13 | 1.410814E-14 | -4.914631E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.61 | mm | 0.0264 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
