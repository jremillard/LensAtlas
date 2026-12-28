# Wide-angle lens, 13 elements, 8.244 mm, f/2.79

- lens: US10690893B2/example-3
- source: US10690893B2
- example: Example 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.244
- f_number: 2.79
- half_field_deg: 50.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 13 elements and 4 aspheric surfaces. The focal length is 8.244 mm at f/2.79, with a half field
of 50.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.17896 | 4 | 1.58481 / 66.95 | element 1 |
| 2 | 12.86691 | 5.401 | air |  |
| 3 | 69.70199 | 2.285 | 1.56867 / 58.27 | element 2, asphere |
| 4 | 11.35606 | 4.548 | air | asphere |
| 5 | -57.75121 | 2.307 | 1.497 / 81.54 | element 3 |
| 6 | 15.66322 | 1.403 | air |  |
| 7 | 36.43904 | 1.3 | 1.92 / 19.99 | element 4 |
| 8 | 7.0584 | 5.207 | 1.68714 / 30.92 | element 5 |
| 9 | -24.97 | 0.8 | air |  |
| 10 | -11.58645 | 0.95 | 1.61493 / 62.32 | element 6 |
| 11 | -37.87944 | 0.386 | air |  |
| 12 | 26.21322 | 3.5 | 1.72539 / 28.73 | element 7 |
| 13 | -18.30061 | 2.52 | air |  |
| 14 | infinity | 7.671 | air | stop |
| 15 | 25.77919 | 1.2 | 1.89309 / 38.69 | element 8 |
| 16 | 10.55683 | 4.61 | 1.497 / 81.54 | element 9 |
| 17 | -25.77649 | 3.704 | air |  |
| 18 | 28.75173 | 1.1 | 1.78273 / 37.08 | element 10 |
| 19 | 13.18996 | 6.447 | 1.497 / 81.54 | element 11 |
| 20 | -19.33384 | 1 | air |  |
| 21 | -24.2111 | 1 | 1.81515 / 24.24 | element 12 |
| 22 | -100.10752 | 2.549 | air |  |
| 23 | 39.55585 | 4.504 | 1.69098 / 52.95 | element 13, asphere |
| 24 | -60.34343 | 5 | air | asphere |
| 25 | infinity | 1 | 1.51633 / 64.14 |  |
| 26 | infinity | 6.856 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.1711942E-03 | 3.2692969E-05 | -7.4867099E-05 | 1.0840845E-05 | 4.6637371E-07 | -2.0436275E-07 | 1.1771448E-09 |
| 4 | 0 | 1.2272858E-03 | 1.2917096E-04 | -8.9939747E-05 | -1.2194867E-05 | 8.8047176E-06 | -3.3096153E-07 | -2.7679652E-07 |
| 23 | 0 | 1.0542657E-06 | -5.924079E-06 | -2.4559309E-06 | 7.1864435E-07 | -4.5140169E-08 | -2.9675997E-09 | 9.2717041E-11 |
| 24 | 0 | 2.5094717E-05 | -8.0239367E-06 | -3.1022725E-07 | -1.4527491E-08 | 1.7533601E-10 | 2.5486277E-10 | 4.5714608E-11 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 3 | 2.1169072E-09 | -2.6971186E-11 | -1.2596588E-11 | 6.8664075E-14 | 3.1717031E-14 | -3.0886273E-16 | 2.4785896E-17 |
| 4 | 1.7019673E-08 | 4.8090342E-09 | -2.142156E-10 | -4.8488866E-11 | 9.9181869E-13 | 1.1160816E-13 | -2.0750252E-14 |
| 23 | -2.373257E-10 | 7.9773223E-11 | -5.0440353E-12 | -8.5032836E-13 | 1.9796596E-13 | -2.1031463E-14 | 1.2678276E-15 |
| 24 | 4.4578464E-12 | 2.7115305E-13 | 2.3325936E-14 | -3.5555012E-16 | -1.2068916E-15 | 4.6047448E-17 | -6.7151325E-18 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 3 | 4.8195569E-18 | 1.2319623E-18 | -1.3644274E-19 |
| 4 | 4.0740169E-15 | 4.8963979E-16 | -6.4663177E-17 |
| 23 | -3.2536419E-17 | 0 | 0 |
| 24 | 8.2057632E-19 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.244 | mm | 0.033 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 12.515 | mm | 0.0501 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
