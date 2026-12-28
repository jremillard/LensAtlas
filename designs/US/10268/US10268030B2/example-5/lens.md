# Camera lens, 15 elements, 16.499 mm, f/4.1

- lens: US10268030B2/example-5
- source: US10268030B2
- example: Example 5, TABLE-US-00017 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.499
- f_number: 4.1
- half_field_deg: 42.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 15
elements and 8 aspheric surfaces. The focal length is 16.499 mm at f/4.1, with a half field of 42.7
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
- Half field: 42.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.84028 | 2.218 | 1.85896 / 22.73 | element 1 |
| 2 | 63.33073 | 8.802 | 1.72916 / 54.68 | element 2 |
| 3 | 565.15955 | 0.696 | air |  |
| 4 | 62.33278 | 5.726 | 1.788 / 47.37 | element 3 |
| 5 | 176.18104 | 0.375 | air |  |
| 6 | 147.78713 | 1.156 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 12.23006 | 6.861 | air | asphere |
| 8 | -37.62172 | 0.994 | 1.883 / 40.76 | element 5 |
| 9 | 252.02377 | 0.433 | air |  |
| 10 | 31.23952 | 3.235 | 1.95906 / 17.47 | element 6 |
| 11 | -247.79672 | 10.276 | air |  |
| 12 | -69.22427 | 0.897 | 1.7433 / 49.33 | element 7, asphere |
| 13 | 42.79348 | 5.426 | air | asphere |
| 14 | 16.78835 | 6.024 | 1.62263 / 58.16 | element 8, asphere |
| 15 | -32.91411 | 1 | air | asphere |
| 16 | infinity | 2.8 | air | stop |
| 17 | 23.6071 | 5.324 | 1.59522 / 67.73 | element 9 |
| 18 | -15.83007 | 1.219 | 1.92286 / 18.9 | element 10 |
| 19 | -41.35888 | 2.064 | air |  |
| 20 | -275.40556 | 2.335 | 1.95906 / 17.47 | element 11 |
| 21 | -41.58785 | 0.76 | 1.762 / 40.1 | element 12 |
| 22 | 21.04996 | 1.998 | air |  |
| 23 | -442.79077 | 2.501 | 1.58313 / 59.46 | element 13, asphere |
| 24 | -24.12246 | 0.822 | air | asphere |
| 25 | -16.83116 | 0.807 | 1.6393 / 44.87 | element 14 |
| 26 | -43.5299 | 1.315 | air |  |
| 27 | -72.69367 | 3.794 | 1.85545 / 36.6 | element 15 |
| 28 | -30.99803 | 12.058 | air |  |
| 29 | infinity | 2.15 | 1.54763 / 54.98 |  |
| 30 | infinity | 1.31 | air |  |
| 31 | infinity | 0.7 | 1.49784 / 54.98 |  |
| 32 | infinity | 1.139 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 6 | -5.7407355 | 7.6063356E-05 | -8.7574601E-06 | 2.1008206E-07 | 3.7947164E-09 | 1.1037648E-09 | -1.0470101E-10 | -9.6524991E-13 |
| 7 | -0.957521707 | 1.3388766E-04 | -3.935237E-06 | -3.3557227E-07 | 1.184435E-08 | 2.465616E-08 | -3.5629587E-09 | 3.9174511E-11 |
| 12 | -5.8892222 | -4.1094288E-04 | 2.3416258E-05 | 5.9768415E-06 | -2.6637092E-07 | -6.3757233E-08 | 9.6215681E-10 | -5.2338963E-11 |
| 13 | 3.9796053 | -4.2345418E-04 | 2.363E-05 | 6.5683837E-06 | -3.8911575E-07 | -5.6431719E-08 | -1.3488382E-09 | 3.8292302E-10 |
| 14 | -1.64766979 | 1.2717961E-05 | 2.4082403E-06 | -7.2780838E-07 | 1.4482219E-07 | -3.3322622E-09 | -1.1498503E-09 | -1.342111E-11 |
| 15 | -3.5679056 | 2.8773753E-05 | -2.9983767E-06 | 7.7349992E-07 | -7.1347864E-08 | -4.4643707E-09 | 1.731519E-09 | -3.6710191E-11 |
| 23 | 3.9571827 | -4.7699E-05 | -6.8705676E-06 | -1.9480638E-07 | 1.1125002E-07 | -8.9594651E-08 | 6.2081329E-09 | -3.3612729E-10 |
| 24 | -5.9978175 | -3.6242662E-05 | -8.1085871E-06 | 2.6291956E-06 | -5.4025555E-07 | -1.8088683E-08 | 1.0978712E-08 | -6.3480583E-10 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 6 | 3.4635859E-13 | 7.795643E-15 | -2.2479307E-15 | 7.5946177E-17 | 5.2271073E-19 | -1.6095205E-19 | 9.686092E-21 |
| 7 | 4.2644816E-11 | -5.28336E-12 | 2.3350085E-13 | -1.7567272E-15 | 3.2084888E-16 | -4.7846917E-18 | 1.4394862E-17 |
| 12 | 4.3497557E-11 | 1.4934795E-12 | 6.5191455E-13 | 5.8584181E-14 | 6.0910093E-15 | -9.281342E-15 | 5.9430355E-16 |
| 13 | 3.6111599E-11 | 7.3994285E-12 | -3.5663479E-13 | -7.4169445E-14 | -1.527983E-14 | 1.561658E-15 | -3.5575762E-17 |
| 14 | 1.1874388E-11 | 6.3335113E-13 | -1.5349191E-14 | -2.708797E-14 | 3.7256183E-15 | -2.2042437E-16 | 1.1530944E-17 |
| 15 | -2.0827748E-11 | 1.7731674E-12 | -3.2158046E-14 | -7.9320914E-15 | 4.5986332E-15 | -5.6286412E-16 | 1.055894E-17 |
| 23 | 1.5288657E-10 | 1.8326919E-11 | -8.1003856E-12 | -2.2338393E-12 | 3.0252193E-13 | 1.4024912E-14 | 2.7078402E-14 |
| 24 | -2.5427471E-10 | 5.8081104E-11 | -2.3378928E-12 | -4.3865166E-13 | -7.8030351E-14 | 1.9882625E-14 | -1.2678032E-15 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 6 | -4.7758223E-22 | 5.9928514E-23 | -2.4788905E-24 |
| 7 | -3.0285594E-18 | 1.412761E-19 | 9.7949097E-23 |
| 12 | 3.5215147E-17 | 1.020589E-18 | -3.3806082E-19 |
| 13 | 1.3659792E-17 | -2.8631839E-19 | -6.3836667E-20 |
| 14 | -2.3585493E-18 | 2.2512974E-19 | -5.0431697E-21 |
| 15 | 3.1025846E-18 | -4.4775535E-19 | 2.400949E-20 |
| 23 | -4.0615262E-15 | -5.2289418E-16 | 7.9068623E-17 |
| 24 | 6.8949222E-16 | -1.3621247E-16 | 7.0692026E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.499 | mm | 0.066 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
