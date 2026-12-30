# Zoom lens, 17 elements, 10.33 to 19.39 mm, f/4.08 to 4.12

- lens: US12754403B2/example-7
- source: US12754403B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.33 to 19.39
- f_number: 4.08 to 4.12
- half_field_deg: 61.35 to 48.13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
17 elements and 5 aspheric surfaces. The focal length is 10.33 to 19.39 mm at f/4.08 to 4.12, with a
half field of 61.35 to 48.13 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d11 | d12 | d14 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.33 | 4.08 | 61.35 | 3.98 | 18.86 | 3.18 | 4.5 | 3.86 |
| 2 | 15 | 4.08 | 55.27 | 2.86 | 6.19 | 4.32 | 3.36 | 12.35 |
| 3 | 19.39 | 4.12 | 48.13 | 1.1 | 1.2 | 4.18 | 3.5 | 20.15 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.468 | 3 | 1.58313 / 59.4 | element 1, asphere |
| 2 | 18.279 | 10.33 | air | asphere |
| 3 | 41.125 | 1.23 | 1.91082 / 35.2 | element 2 |
| 4 | 18.235 | 7.5 | air |  |
| 5 | 34.985 | 1.15 | 1.59282 / 68.6 | element 3 |
| 6 | 18.756 | 9.56 | air |  |
| 7 | -34.618 | 1.1 | 1.43875 / 94.7 | element 4 |
| 8 | 29.346 | 5.41 | 1.883 / 40.8 | element 5 |
| 9 | -90.407 | d9 | air |  |
| 10 | -56.739 | 1 | 1.76385 / 48.5 | element 6 |
| 11 | -112.66 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 63.09 | 1.59 | 1.72047 / 34.7 | element 7 |
| 14 | -227.32 | d14 | air |  |
| 15 | 21.699 | 0.69 | 1.8081 / 22.8 | element 8 |
| 16 | 10.106 | 5.14 | 1.673 / 38.3 | element 9 |
| 17 | 121.574 | 0.7 | air |  |
| 18 | -51.133 | 0.55 | 1.883 / 40.8 | element 10 |
| 19 | 13.133 | 2.71 | 1.92286 / 20.9 | element 11 |
| 20 | 38.53 | 0.35 | air |  |
| 21 | 19.973 | 5.25 | 1.497 / 81.5 | element 12 |
| 22 | -31.304 | 0.15 | air | asphere |
| 23 | 18.415 | 0.64 | 2.0509 / 26.9 | element 13 |
| 24 | 11.103 | 8.58 | 1.497 / 81.5 | element 14 |
| 25 | -41.834 | 0.35 | air |  |
| 26 | 22 | 0.9 | 1.883 / 40.8 | element 15 |
| 27 | 16.493 | 5.28 | air |  |
| 28 | -23.968 | 1.9 | 1.854 / 40.4 | element 16, asphere |
| 29 | -43.861 | d29 | air | asphere |
| 30 | -345.096 | 6.53 | 1.497 / 81.5 | element 17 |
| 31 | -35.363 | 12.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 9.61528E-06 | -3.60704E-08 | 5.97941E-11 | -5.54186E-14 | 2.90939E-17 | -6.66932E-21 |
| 2 | -1.23054 | 2.50795E-05 | -3.04254E-08 | -9.21626E-11 | 3.40025E-13 | -3.47266E-16 | 9.28758E-20 |
| 22 | 0 | 2.19912E-05 | -6.02422E-08 | -9.31268E-10 | 8.72477E-12 | -1.88516E-14 | 0 |
| 28 | 0 | 1.68018E-04 | -1.88198E-06 | 1.28345E-08 | -9.7559E-11 | 4.53596E-13 | 0 |
| 29 | 0 | 1.65677E-04 | -1.34196E-06 | 4.55621E-09 | -6.90232E-12 | 1.71906E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.33 | mm | 0.0413 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.36 | mm | 0.0494 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 15 | mm | 0.06 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 12.36 | mm | 0.0494 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 19.39 | mm | 0.0776 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 12.36 | mm | 0.0494 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
