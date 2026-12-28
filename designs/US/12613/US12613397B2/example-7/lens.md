# Camera lens, 13 elements, 56.68 mm, f/1.75

- lens: US12613397B2/example-7
- source: US12613397B2
- example: Example 7, TABLE-US-00019 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 56.68
- f_number: 1.75
- half_field_deg: 26.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
13 elements and 4 aspheric surfaces. The focal length is 56.68 mm at f/1.75, with a half field of
26.3 degrees.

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
- Half field: 26.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -74.2002 | 1.5004 | 1.62589 / 35.71 | element 1 |
| 2 | 54.7951 | 4.5676 | air |  |
| 3 | 67.2973 | 10.3301 | 1.8485 / 43.79 | element 2 |
| 4 | -91.8786 | 10.5 | air |  |
| 5 | 36.0389 | 6.9203 | 1.497 / 81.54 | element 3 |
| 6 | -673.5026 | 0.6005 | air |  |
| 7 | 195.91 | 1.2104 | 1.7888 / 28.43 | element 4 |
| 8 | 29.3996 | 3.0504 | 1.95906 / 17.47 | element 5 |
| 9 | 46.3189 | 4.3619 | air |  |
| 10 | infinity | 7.2745 | air | stop |
| 11 | -22.9652 | 1.5064 | 1.77288 / 49.52 | element 6, asphere |
| 12 | -23.073 | 0.4999 | air | asphere |
| 13 | -34.3566 | 1.2696 | 1.60342 / 38.01 | element 7 |
| 14 | 34.2968 | 7.8557 | 1.883 / 39.22 | element 8 |
| 15 | -38.9773 | 0.5 | air |  |
| 16 | -44.0475 | 1.2501 | 1.62589 / 35.71 | element 9 |
| 17 | 30.0091 | 9.1601 | 1.497 / 81.54 | element 10 |
| 18 | -31.2278 | 1.8 | air |  |
| 19 | 89.0283 | 6.0002 | 2.0509 / 26.94 | element 11 |
| 20 | -60.9661 | 1.5201 | 1.7888 / 28.43 | element 12 |
| 21 | 42.6519 | 8.3048 | air |  |
| 22 | -362.5889 | 5.8667 | 1.68948 / 31.02 | element 13, asphere |
| 23 | -49603.468 | 18.5774 | air | asphere |
| 24 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 25 | infinity | 1.1168 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 11 | 0 | 2.5834482E-05 | 1.4230447E-07 | 1.0863765E-09 | -7.1869644E-12 | -1.8017228E-14 | 1.9336504E-16 | 2.104118E-19 |
| 12 | 0 | 3.5233375E-05 | 1.2017891E-07 | 1.3469675E-09 | -9.4293828E-12 | 4.3520165E-15 | 1.2332495E-16 | -1.1370078E-20 |
| 22 | 0 | -1.9489798E-05 | 4.5980287E-09 | -1.3030472E-10 | 4.6758898E-13 | -9.1351399E-16 | -1.0803165E-18 | 3.728667E-21 |
| 23 | 0 | -1.8756029E-05 | -1.4958224E-09 | -1.1231071E-11 | -1.9986449E-14 | 8.1504928E-17 | -1.41991E-19 | -6.3534328E-22 |

| surface | A18 | A20 |
|---|---|---|
| 11 | -4.799519E-21 | 1.0653244E-23 |
| 12 | -3.0882641E-21 | 7.9618424E-24 |
| 22 | 2.3552136E-24 | -1.6142404E-26 |
| 23 | 1.9831483E-24 | -1.964518E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 56.68 | mm | 0.227 | printed | TABLE-US-00019 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 21.8 | mm | 0.0872 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
