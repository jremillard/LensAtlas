# Zoom lens, 19 elements, 4.58 to 178.99 mm, f/1.65 to 4.93

- lens: US11391932B2/reference-example
- source: US11391932B2
- example: Numerical Reference Example, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.58 to 178.99
- f_number: 1.65 to 4.93
- half_field_deg: 34.96 to 1.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 19 elements and 2 aspheric surfaces. The focal length is 4.58 to 178.99 mm at
f/1.65 to 4.93, with a half field of 34.96 to 1.02 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 | d17 | d27 | d30 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.58 | 1.65 | 34.96 | 0.65 | 47.8 | 24 | 2.8 | 3.24 | 5.882331 |
| 2 | 50.1 | 3.1 | 3.65 | 38.37 | 10.08 | 9.84 | 11.29 | 8.92 | 5.890451 |
| 3 | 178.99 | 4.93 | 1.02 | 46.65 | 1.8 | 1.44 | 19.74 | 8.86 | 5.930006 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.623 | 1.5 | 1.804 / 46.5 | element 1 |
| 2 | 35.27 | 15.44 | 1.497 / 81.5 | element 2 |
| 3 | 309.096 | 0.15 | air |  |
| 4 | 49.15 | 1.33 | 1.6968 / 55.5 | element 3 |
| 5 | 29.471 | 4.7 | 1.497 / 81.5 | element 4 |
| 6 | 46.181 | 0.15 | air |  |
| 7 | 32.027 | 10.53 | 1.497 / 81.5 | element 5 |
| 8 | 139.315 | d8 | air |  |
| 9 | 95.849 | 0.72 | 1.804 / 46.5 | element 6 |
| 10 | 8.842 | 4.18 | air |  |
| 11 | -51.991 | 0.52 | 1.804 / 46.5 | element 7 |
| 12 | 17.109 | 3.66 | air |  |
| 13 | -15.631 | 0.51 | 1.6968 / 55.5 | element 8 |
| 14 | -283.354 | 0.1 | air |  |
| 15 | 53.07 | 2.8 | 1.85478 / 24.8 | element 9 |
| 16 | -22.345 | d16 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | 14.928 | 8.5 | 1.497 / 81.5 | element 10 |
| 19 | 53.241 | 3.69 | air |  |
| 20 | 13.879 | 4.5 | 1.58313 / 59.4 | element 11, asphere |
| 21 | 190.08 | 0.7 | air | asphere |
| 22 | -79.501 | 0.6 | 1.74951 / 35.3 | element 12 |
| 23 | 10.848 | 4.45 | 1.497 / 81.5 | element 13 |
| 24 | 2155.993 | 0.15 | air |  |
| 25 | 24.368 | 3.85 | 1.497 / 81.5 | element 14 |
| 26 | -14.465 | 0.5 | 1.6968 / 55.5 | element 15 |
| 27 | -31.531 | d27 | air |  |
| 28 | 210.861 | 2.34 | 1.95906 / 17.5 | element 16 |
| 29 | -14.204 | 0.5 | 1.91082 / 35.3 | element 17 |
| 30 | 8.477 | d30 | air |  |
| 31 | 13.62 | 3.75 | 1.60311 / 60.6 | element 18 |
| 32 | -10.989 | 0.5 | 1.84666 / 23.8 | element 19 |
| 33 | -15.965 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | -0.576587 | -6.40334E-07 | 6.47135E-08 | -4.98319E-09 | -6.0351E-11 |
| 21 | 0 | 5.88415E-05 | 3.11596E-07 | -2.18492E-08 | 1.14066E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.58 | mm | 0.0183 | printed | lens table of Numerical Reference Example in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.86 | mm | 0.0234 | printed | lens table of Numerical Reference Example in text.md |
| f_2 | focal length | position 2 | 50.1 | mm | 0.2 | printed | lens table of Numerical Reference Example in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.86 | mm | 0.0251 | printed | lens table of Numerical Reference Example in text.md |
| f_3 | focal length | position 3 | 178.99 | mm | 0.716 | printed | lens table of Numerical Reference Example in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5.86 | mm | 0.0895 | printed | lens table of Numerical Reference Example in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 5.89045). The
  patent means something else, or the number was misread.
