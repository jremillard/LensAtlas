# Zoom lens, 12 elements, 5 to 57.54 mm, f/1.67 to 2.36

- lens: US8670186B2/example-8
- source: US8670186B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5 to 57.54
- f_number: 1.67 to 2.36
- half_field_deg: 32.6 to 3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujifilm Corporation from the patent "Zoom lens and image pickup apparatus". It has
12 elements and 4 aspheric surfaces. The focal length is 5 to 57.54 mm at f/1.67 to 2.36, with a
half field of 32.6 to 3 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d17 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 5 | 1.67 | 32.6 | 0.85 | 23.4 | 9.12 | 0.93 |
| 2 | 57.54 | 2.36 | 3 | 22.87 | 1.38 | 7.4 | 2.65 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.8167 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 27.2759 | 6.31 | 1.497 / 81.5 | element 2 |
| 3 | -201.539 | 0.1 | air |  |
| 4 | 24.6531 | 3.5 | 1.7725 / 49.6 | element 3 |
| 5 | 75.9528 | d5 | air |  |
| 6 | -9823.7033 | 0.6 | 1.883 / 40.8 | element 4 |
| 7 | 5.8383 | 2.6 | air |  |
| 8 | -192.8129 | 0.61 | 1.90366 / 31.3 | element 5 |
| 9 | 10.439 | 2.8 | 1.92286 / 18.9 | element 6 |
| 10 | -68.1109 | 0.1 | air |  |
| 11 | 38.0272 | 1.1 | 1.53105 / 55.5 | element 7, asphere |
| 12 | 24.3339 | d12 | air | asphere |
| 13 | infinity | 1.4 | air | stop |
| 14 | 9.1243 | 3.2 | 1.80348 / 40.5 | element 8, asphere |
| 15 | 114.4691 | 0.18 | air | asphere |
| 16 | 12.0694 | 0.6 | 1.84666 / 23.8 | element 9 |
| 17 | 6.8158 | d17 | air |  |
| 18 | 27.1595 | 2.2 | 1.50019 / 65 | element 10 |
| 19 | -16.0478 | 0.7 | air |  |
| 20 | -9.4286 | 0.55 | 1.92 / 19 | element 11 |
| 21 | -15.7593 | 0.1 | air |  |
| 22 | 297.3325 | 1.8 | 1.58337 / 61.8 | element 12 |
| 23 | -13.0693 | d23 | air |  |
| 24 | infinity | 12.8 | 1.70155 / 41.1 |  |
| 25 | infinity | 3.55 | 1.5168 / 64.2 |  |
| 26 | infinity | 1.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 11 | 0.2665952 | -2.0553727E-03 | 7.0350589E-04 | 5.3380853E-06 | -4.5570313E-07 | -2.996326E-08 | -5.786241E-08 | 1.7540704E-08 |
| 12 | 0.1645914 | -2.0385785E-03 | 2.9974252E-04 | 6.4317051E-06 | -1.1853777E-06 | -5.6529088E-07 | -2.5866563E-07 | -2.1575259E-08 |
| 14 | -0.0396861 | 1.3711827E-04 | -8.7090908E-05 | 1.6800319E-06 | -1.1150609E-06 | 1.1408498E-07 | 4.0840574E-08 | -1.5000247E-08 |
| 15 | 0.0065562 | 2.2292232E-04 | 1.2285652E-05 | -8.3971441E-07 | 1.5379468E-06 | -4.4114473E-08 | -9.720322E-08 | 1.8394043E-08 |

| surface | A10 |
|---|---|
| 11 | 2.5262445E-08 |
| 12 | 4.1231559E-08 |
| 14 | 1.2248868E-09 |
| 15 | -8.2286094E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 57.54 | mm | 0.23 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
