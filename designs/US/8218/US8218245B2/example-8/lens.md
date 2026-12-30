# Zoom lens, 16 elements, 14.28 to 180 mm, f/3.65 to 5.89

- lens: US8218245B2/example-8
- source: US8218245B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 14.28 to 180
- f_number: 3.65 to 5.89
- half_field_deg: 39.2 to 3.48
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens". It has 16 elements and 4 aspheric
surfaces. The focal length is 14.28 to 180 mm at f/3.65 to 5.89, with a half field of 39.2 to 3.48
degrees. The table gives 5 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d16 | d22 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 14.28 | 3.65 | 39.2 | 0.1 | 21.48 | 8.9 | 0.56 |
| 2 | 26.61 | 4.59 | 22.44 | 9.71 | 11.98 | 3.55 | 16.05 |
| 3 | 50.1 | 5.16 | 12.225 | 27.16 | 7.46 | 1.48 | 31.84 |
| 4 | 94.99 | 5.62 | 6.54 | 47.52 | 4.7 | 0.64 | 40.24 |
| 5 | 180 | 5.89 | 3.485 | 59.98 | 1.1 | 0.1 | 50 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.928 | 1.55 | 1.85026 / 32.27 | element 1 |
| 2 | 53.25 | 0.15 | air |  |
| 3 | 52.545 | 8 | 1.43875 / 94.93 | element 2 |
| 4 | -593.994 | 0.15 | air |  |
| 5 | 61.008 | 4.3 | 1.497 / 81.54 | element 3 |
| 6 | 195.019 | d6 | air |  |
| 7 | 62.48 | 0.08 | 1.5194 / 51.94 | element 4, asphere |
| 8 | 68.588 | 1.4 | 1.883 / 40.76 | element 5 |
| 9 | 13.115 | 6.2 | air |  |
| 10 | -43.456 | 1.2 | 1.59201 / 67.02 | element 6 |
| 11 | 17.953 | 0.17 | air |  |
| 12 | 18.433 | 4.5 | 1.68893 / 31.07 | element 7 |
| 13 | -75.648 | 3.18 | air |  |
| 14 | -20.745 | 1.3 | 1.6968 / 55.53 | element 8 |
| 15 | 21.925 | 2.75 | 1.801 / 34.97 | element 9 |
| 16 | -147.418 | d16 | air |  |
| 17 | infinity | 1.41 | air | stop |
| 18 | 32.197 | 3.4 | 1.497 / 81.54 | element 10 |
| 19 | -48.659 | 0.15 | air |  |
| 20 | 24.688 | 5.1 | 1.58267 / 46.42 | element 11 |
| 21 | -22.064 | 1 | 1.8061 / 40.92 | element 12 |
| 22 | 33.231 | d22 | air |  |
| 23 | 16.483 | 3.8 | 1.497 / 81.54 | element 13, asphere |
| 24 | 138.428 | 0.15 | air | asphere |
| 25 | 52.558 | 2.4 | 1.51633 / 64.14 | element 14 |
| 26 | -86.807 | 0.15 | air |  |
| 27 | -126.753 | 1.1 | 1.79952 / 42.22 | element 15 |
| 28 | 16.842 | 4.9 | 1.51633 / 64.14 | element 16 |
| 29 | -80.871 | d29 | air | asphere |
| 30 | infinity | 4.57 | 1.51633 / 64.14 |  |
| 31 | infinity | 31.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -61.336 | 4.39741E-05 | -1.88765E-07 | 6.33712E-10 | -1.12638E-12 |
| 23 | 0.026 | -1.19607E-05 | -3.2058E-08 | -3.16624E-10 | 8.98739E-12 |
| 24 | -249.337 | -2.013E-05 | -3.24072E-07 | 2.27139E-09 | 1.47374E-12 |
| 29 | -127.935 | 5.54887E-05 | 7.74653E-07 | -3.35567E-09 | 3.33225E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.28 | mm | 0.0571 | printed | lens table of Example 8 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 34.58 | mm | 0.138 | printed | lens table of Example 8 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.2 deg, position 1 | 11.15 | mm | 0.223 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 26.61 | mm | 0.106 | printed | lens table of Example 8 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 50.08 | mm | 0.2 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 50.1 | mm | 0.2 | printed | lens table of Example 8 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 65.87 | mm | 0.263 | printed | lens table of Example 8 in text.md |
| f_4 | focal length | position 4 | 94.99 | mm | 0.38 | printed | lens table of Example 8 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 74.28 | mm | 0.297 | printed | lens table of Example 8 in text.md |
| f_5 | focal length | position 5 | 180 | mm | 0.72 | printed | lens table of Example 8 in text.md |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 84.03 | mm | 0.336 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
