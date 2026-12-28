# Camera lens, 15 elements, 16.502 mm, f/4.1

- lens: US10268030B2/example-3
- source: US10268030B2
- example: Example 3, TABLE-US-00009 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.502
- f_number: 4.1
- half_field_deg: 43
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 15
elements and 8 aspheric surfaces. The focal length is 16.502 mm at f/4.1, with a half field of 43
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126.32067 | 1.625 | 1.85896 / 22.73 | element 1 |
| 2 | 62.44734 | 8.698 | 1.72916 / 54.68 | element 2 |
| 3 | 605.74875 | 0.634 | air |  |
| 4 | 62.45092 | 5.599 | 1.788 / 47.37 | element 3 |
| 5 | 176.97 | 0.377 | air |  |
| 6 | 142.52356 | 0.998 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 12.25326 | 6.856 | air | asphere |
| 8 | -37.71493 | 0.84 | 1.883 / 40.76 | element 5 |
| 9 | 258.54743 | 0.35 | air |  |
| 10 | 30.86521 | 3.306 | 1.95906 / 17.47 | element 6 |
| 11 | -259.24062 | 10.399 | air |  |
| 12 | -68.64488 | 0.902 | 1.7433 / 49.33 | element 7, asphere |
| 13 | 42.72399 | 5.402 | air | asphere |
| 14 | 16.8375 | 5.883 | 1.62263 / 58.16 | element 8, asphere |
| 15 | -32.87176 | 0.999 | air | asphere |
| 16 | infinity | 2.8 | air | stop |
| 17 | 23.70008 | 5.332 | 1.59522 / 67.73 | element 9 |
| 18 | -15.75531 | 0.984 | 1.92286 / 18.9 | element 10 |
| 19 | -41.63743 | 2.065 | air |  |
| 20 | -283.88368 | 2.1 | 1.95906 / 17.47 | element 11 |
| 21 | -41.77644 | 0.76 | 1.762 / 40.1 | element 12 |
| 22 | 21.12874 | 1.998 | air |  |
| 23 | -397.4595 | 2.186 | 1.58313 / 59.46 | element 13, asphere |
| 24 | -24.17255 | 2.471 | air | asphere |
| 25 | -16.79569 | 1.131 | 1.6393 / 44.87 | element 14 |
| 26 | -43.94006 | 1 | air |  |
| 27 | -75.37021 | 3.79 | 1.85545 / 36.6 | element 15 |
| 28 | -30.8592 | 10.74 | air |  |
| 29 | infinity | 2.15 | 1.54763 / 54.98 |  |
| 30 | infinity | 1.31 | air |  |
| 31 | infinity | 0.7 | 1.49784 / 54.98 |  |
| 32 | infinity | 1.136 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 6 | -5.6979493 | 7.606475E-05 | -8.7593788E-06 | 2.099116E-07 | 3.7888299E-09 | 1.1025562E-09 | -1.048463E-10 | -9.684657E-13 |
| 7 | -0.957211857 | 1.3391504E-04 | -3.8992272E-06 | -3.3100258E-07 | 1.2557411E-08 | 2.4691201E-08 | -3.5609949E-09 | 3.9206552E-11 |
| 12 | -5.971024 | -4.106536E-04 | 2.3445393E-05 | 5.9814555E-06 | -2.6476977E-07 | -6.4410073E-08 | 1.0060353E-09 | -4.430439E-11 |
| 13 | 3.9907493 | -4.2327888E-04 | 2.3683883E-05 | 6.5807494E-06 | -3.8875199E-07 | -5.7054286E-08 | -1.3189084E-09 | 3.8978103E-10 |
| 14 | -1.64690592 | 1.1912579E-05 | 2.4243028E-06 | -7.2289754E-07 | 1.457192E-07 | -3.1319741E-09 | -1.1988187E-09 | -1.1576661E-11 |
| 15 | -3.5824448 | 2.9989087E-05 | -3.0130672E-06 | 7.7393493E-07 | -7.0807881E-08 | -4.5753743E-09 | 1.7435848E-09 | -3.4373659E-11 |
| 23 | -5.9790084 | -4.4924634E-05 | -6.7585109E-06 | -1.4819817E-07 | 1.1439703E-07 | -8.9532187E-08 | 6.3953964E-09 | -3.4568536E-10 |
| 24 | -5.9985687 | -3.7843289E-05 | -8.2534165E-06 | 2.6126962E-06 | -5.4008836E-07 | -1.7932413E-08 | 1.1081769E-08 | -6.3587177E-10 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 6 | 3.46256E-13 | 7.7960208E-15 | -2.2479288E-15 | 7.5943702E-17 | 5.2151841E-19 | -1.6110915E-19 | 9.672892E-21 |
| 7 | 4.2637526E-11 | -5.2867373E-12 | 2.3328759E-13 | -1.7787489E-15 | 3.1908008E-16 | -4.935128E-18 | 1.439134E-17 |
| 12 | 4.3357594E-11 | 1.2193627E-12 | 6.7350004E-13 | 6.0660665E-14 | 6.2924297E-15 | -9.3615761E-15 | 5.9376991E-16 |
| 13 | 3.6525693E-11 | 7.1611072E-12 | -3.4395237E-13 | -7.389584E-14 | -1.5390877E-14 | 1.5759736E-15 | -3.3006897E-17 |
| 14 | 1.2044858E-11 | 6.0451698E-13 | -1.9664507E-14 | -2.6728975E-14 | 3.7611701E-15 | -2.1812638E-16 | 1.1566551E-17 |
| 15 | -2.070122E-11 | 1.7585962E-12 | -4.6384665E-14 | -7.4999688E-15 | 4.6175918E-15 | -5.6267543E-16 | 1.1941218E-17 |
| 23 | 1.5370344E-10 | 1.8188E-11 | -8.0857974E-12 | -2.2277297E-12 | 2.979759E-13 | 1.4438387E-14 | 2.7077468E-14 |
| 24 | -2.5442576E-10 | 5.7902007E-11 | -2.3670126E-12 | -4.429639E-13 | -7.8862771E-14 | 1.9738994E-14 | -1.2745841E-15 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 6 | -4.7826089E-22 | 6.0007006E-23 | -2.4650259E-24 |
| 7 | -3.0289066E-18 | 1.4130318E-19 | 9.4161827E-23 |
| 12 | 3.5862958E-17 | 1.0329786E-18 | -3.415606E-19 |
| 13 | 1.3213087E-17 | -2.5194651E-19 | -6.6100457E-20 |
| 14 | -2.437805E-18 | 2.2792787E-19 | -4.9068793E-21 |
| 15 | 3.0925946E-18 | -4.5107726E-19 | 2.3531059E-20 |
| 23 | -4.0774605E-15 | -5.2216894E-16 | 7.9384687E-17 |
| 24 | 6.9035185E-16 | -1.3597856E-16 | 7.1661559E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.502 | mm | 0.066 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
