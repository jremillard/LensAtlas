# Zoom lens, 13 elements, 18.94 to 54.55 mm, f/3.65 to 5.54

- lens: US9122044B2/example-6
- source: US9122044B2
- example: Example 6, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.94 to 54.55
- f_number: 3.65 to 5.54
- half_field_deg: 39.4 to 14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM CORPORATION from the patent "Zoom lens and imaging apparatus". It has 13
elements and 6 aspheric surfaces. The focal length is 18.94 to 54.55 mm at f/3.65 to 5.54, with a
half field of 39.4 to 14 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d17 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.94 | 3.65 | 39.4 | 0.67 | 13.02 | 3.8 | 2.7 | 2.450171 |
| 2 | 32.14 | 4.51 | 23.3 | 12.57 | 7.07 | 2.39 | 13.41 | 2.452103 |
| 3 | 54.55 | 5.54 | 14 | 24.81 | 2.7 | 4.71 | 23.8 | 2.446809 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.0807 | 1.36 | 1.92286 / 18.9 | element 1 |
| 2 | 39.7599 | 5.85 | 1.83481 / 42.73 | element 2 |
| 3 | 434.7079 | d3 | air |  |
| 4 | 144.1978 | 1 | 1.61772 / 49.81 | element 3 |
| 5 | 9.4875 | 5.1 | air |  |
| 6 | -168.7218 | 1.05 | 1.69098 / 52.95 | element 4, asphere |
| 7 | 27.6918 | 0.79 | air | asphere |
| 8 | 18.0991 | 2.3 | 1.92286 / 18.9 | element 5 |
| 9 | 39.0441 | d9 | air |  |
| 10 | infinity | 1.3 | air | stop |
| 11 | 12.9099 | 2.89 | 1.80348 / 40.44 | element 6, asphere |
| 12 | 48.0334 | 1.45 | air | asphere |
| 13 | -785.6898 | 0.71 | 1.8 / 29.84 | element 7 |
| 14 | 12.0133 | 4 | 1.497 / 81.54 | element 8 |
| 15 | -11.3236 | 2.2 | air |  |
| 16 | -30.5726 | 1 | 1.58313 / 59.46 | element 9, asphere |
| 17 | 40.0128 | d17 | air | asphere |
| 18 | 37.7249 | 2.7 | 1.79952 / 42.22 | element 10 |
| 19 | -48.0756 | 2.8 | air |  |
| 20 | -35.9781 | 0.81 | 1.79952 / 42.22 | element 11 |
| 21 | 18.0015 | 3.85 | 1.58313 / 59.38 | element 12 |
| 22 | -448.3441 | d22 | air |  |
| 23 | 62.7747 | 3.6 | 1.834 / 37.16 | element 13 |
| 24 | -302.409 | 11.83 | air |  |
| 25 | infinity | 2.85 | 1.54763 / 54.98 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 7.3136356E-04 | -3.9673281E-04 | 1.22527E-04 | -1.4345667E-05 | 5.5492575E-08 | 5.3667593E-08 | 2.8950568E-09 |
| 7 | 0 | 2.5864349E-04 | -1.342969E-04 | 4.1994909E-05 | -2.1746496E-06 | -7.300219E-07 | 9.1972965E-09 | 8.6427781E-09 |
| 11 | 0 | 4.2196674E-05 | 3.8549245E-05 | 4.6272223E-05 | -7.6838294E-06 | -1.7738288E-06 | 9.2535049E-07 | -1.0316452E-07 |
| 12 | 0 | 5.7465457E-05 | 2.8419913E-04 | -4.485784E-05 | 2.897414E-05 | -5.7689128E-06 | 2.7108821E-07 | -7.5476921E-09 |
| 16 | 0 | 6.1182488E-05 | 1.9312406E-04 | -2.153037E-05 | 6.729772E-07 | 5.255374E-08 | 6.8947577E-10 | -8.4197491E-11 |
| 17 | 0 | 2.9041543E-04 | 1.2776016E-04 | -1.6254849E-05 | 8.7548227E-07 | -9.0865999E-09 | -4.1300182E-10 | 4.6863329E-13 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 6 | -7.8923294E-11 | -1.9208659E-11 | -1.6352392E-12 | -3.3489991E-14 | -3.9605396E-15 | -9.184055E-16 | -7.6099044E-17 |
| 7 | 6.6011681E-10 | -2.5521062E-11 | -1.1351784E-11 | -1.2245975E-12 | -1.3056626E-14 | 1.2102633E-14 | 1.9910283E-15 |
| 11 | 2.4428644E-09 | -9.8908938E-10 | 1.327332E-11 | 3.1493743E-11 | 3.7353639E-12 | -3.3452353E-13 | -7.6635537E-14 |
| 12 | 1.9720962E-08 | -3.2084219E-10 | -4.9626428E-10 | -7.191032E-11 | 7.311035E-12 | 6.0574851E-12 | -8.061643E-13 |
| 16 | -1.8153279E-11 | -3.0560522E-12 | -5.6968159E-13 | -9.9127475E-14 | 4.0504185E-15 | -3.7499312E-15 | 1.5245891E-15 |
| 17 | -5.4442007E-13 | -6.9629279E-13 | -2.6920729E-13 | -6.0905945E-14 | -2.0186753E-14 | -2.0060271E-15 | -1.0303054E-15 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 6 | -1.620891E-17 | 5.6124077E-18 | 6.4459778E-19 | -6.7618371E-20 |
| 7 | 1.0141347E-16 | -1.7217616E-17 | -3.0605258E-18 | 2.2938948E-19 |
| 11 | -1.5164519E-14 | 2.162394E-16 | 5.9771872E-16 | -4.2110104E-17 |
| 12 | -1.7682159E-14 | -1.1328485E-15 | 1.3697099E-15 | -8.3258316E-17 |
| 16 | 8.8549751E-16 | 1.261972E-16 | -7.847616E-18 | 9.0962462E-18 |
| 17 | 2.6896611E-16 | 1.343452E-16 | 4.7281427E-18 | -4.0683929E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.94 | mm | 0.0758 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 32.14 | mm | 0.129 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 54.55 | mm | 0.218 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
