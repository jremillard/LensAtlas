# Zoom lens, 20 elements, 72.1 mm, f/2.91

- lens: US12724248B2/example-9
- source: US12724248B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 72.1
- f_number: 2.91
- half_field_deg: 16.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by SIGMA CORPORATION from the patent "Large aperture ratio telephoto zoom lens". It has
20 elements and 4 aspheric surfaces. The focal length is 72.1 mm at f/2.91, with a half field of
16.42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.42 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 187.98 | 2 | 1.7859 / 43.94 | element 1 |
| 2 | 94.6616 | 8.1932 | 1.437 / 95.1 | element 2 |
| 3 | -919.8502 | 0.15 | air |  |
| 4 | 83.2321 | 8.4267 | 1.437 / 95.1 | element 3 |
| 5 | 6249.7235 | 2 | air |  |
| 6 | 194.9554 | 1.5 | 1.437 / 95.1 | element 4 |
| 7 | 39.881 | 19.8455 | air |  |
| 8 | -89.0379 | 1.1 | 1.55032 / 75.5 | element 5 |
| 9 | 57.2432 | 2.3365 | 1.85883 / 30 | element 6 |
| 10 | 106.5123 | 34.6173 | air |  |
| 11 | 47.8952 | 2.4851 | 1.8707 / 40.73 | element 7 |
| 12 | 76.7883 | 24.1171 | air |  |
| 13 | infinity | 1.2 | air | stop |
| 14 | 61.8479 | 3.1839 | 1.8061 / 40.73 | element 8, asphere |
| 15 | 137.8128 | 0.15 | air |  |
| 16 | 62.3801 | 1.05 | 1.8061 / 33.27 | element 9 |
| 17 | 30.1993 | 7.2818 | 1.437 / 95.1 | element 10 |
| 18 | -386.7306 | 2.418 | air |  |
| 19 | -89.5339 | 2.2295 | 1.80809 / 22.76 | element 11 |
| 20 | -52.4623 | 1.69 | 1.6935 / 53.2 | element 12 |
| 21 | 76.1446 | 1 | air | asphere |
| 22 | 48.4878 | 8.0389 | 1.437 / 95.1 | element 13 |
| 23 | -43.5994 | 1.05 | 1.85451 / 25.15 | element 14 |
| 24 | -571.7137 | 0.9023 | air |  |
| 25 | 66.6207 | 7.6445 | 1.7645 / 49.09 | element 15, asphere |
| 26 | -44.9262 | 8.4098 | air | asphere |
| 27 | -341.2854 | 1.86 | 1.86966 / 20.02 | element 16 |
| 28 | -100.167 | 1.4619 | air |  |
| 29 | -215.1811 | 0.8 | 1.755 / 52.32 | element 17 |
| 30 | 31.8982 | 12.7819 | air |  |
| 31 | 59.9265 | 5.4081 | 1.651 / 56.24 | element 18 |
| 32 | -108.3618 | 4.8535 | air |  |
| 33 | 105.5837 | 1 | 1.437 / 95.1 | element 19 |
| 34 | 47.9091 | 6.3338 | air |  |
| 35 | -44.798 | 1 | 1.497 / 81.61 | element 20 |
| 36 | -15833.3658 | 29.9808 | air |  |
| 37 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 38 | infinity | 1.665482 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 14 | 0 | -2.25179E-06 | -1.59938E-09 | -1.75765E-12 | -1.07944E-15 | 0 | 0 | 0 |
| 21 | 0 | -2.31244E-06 | 2.54535E-08 | -4.67936E-10 | 5.59227E-12 | -4.27844E-14 | 2.06535E-16 | -6.05297E-19 |
| 25 | 4.89993 | -6.50791E-06 | 7.90541E-09 | -6.74929E-11 | 2.228E-13 | -3.40005E-16 | 0 | 0 |
| 26 | -0.23687 | 9.81903E-07 | 4.60125E-09 | -4.80557E-11 | 1.725E-13 | -2.72466E-16 | 0 | 0 |

| surface | A18 | A20 |
|---|---|---|
| 14 | 0 | 0 |
| 21 | 9.78144E-22 | -6.64836E-25 |
| 25 | 0 | 0 |
| 26 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 72.1 | mm | 0.288 | printed | lens table of Example 9 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | lens table of Example 9 in text.md |
| ih | image height of the chief ray, magnitude | 16.42 deg | 21.63 | mm | 0.433 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 1.66548). The
  patent means something else, or the number was misread.
- The space after surface 5, 7, 10, 12, 26, 30, 32 of the patent is variable. The lens is given at
  one setting only, the first that the patent prints.
