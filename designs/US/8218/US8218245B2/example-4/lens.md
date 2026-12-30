# Zoom lens, 16 elements, 14.28 mm, f/3.64

- lens: US8218245B2/example-4
- source: US8218245B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.28
- f_number: 3.64
- half_field_deg: 39.28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens". It has 16 elements and 4 aspheric
surfaces. The focal length is 14.28 mm at f/3.64, with a half field of 39.28 degrees.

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
- Half field: 39.285 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.806 | 2.1 | 1.85026 / 32.27 | element 1 |
| 2 | 55.537 | 0.22 | air |  |
| 3 | 55.183 | 6.59 | 1.497 / 81.54 | element 2 |
| 4 | 2593.257 | 0.2 | air |  |
| 5 | 58.191 | 4.6 | 1.497 / 81.54 | element 3 |
| 6 | 265.264 | 1 | air |  |
| 7 | 87.495 | 0.08 | 1.5194 / 51.94 | element 4, asphere |
| 8 | 55.711 | 1.4 | 1.883 / 40.76 | element 5 |
| 9 | 13.219 | 6.88 | air |  |
| 10 | -26.006 | 1 | 1.60311 / 60.64 | element 6 |
| 11 | 47.99 | 0.2 | air |  |
| 12 | 39.321 | 3.94 | 1.68893 / 31.07 | element 7 |
| 13 | -25.47 | 2.03 | air |  |
| 14 | -17.538 | 1 | 1.6968 / 55.53 | element 8 |
| 15 | 20.538 | 3.3 | 1.801 / 34.97 | element 9 |
| 16 | -177.108 | 19.91 | air |  |
| 17 | infinity | 2.51 | air | stop |
| 18 | 29.528 | 3.3 | 1.497 / 81.54 | element 10 |
| 19 | -53.401 | 0.2 | air |  |
| 20 | 26.783 | 4.9 | 1.58267 / 46.42 | element 11 |
| 21 | -21.738 | 1 | 1.8061 / 40.92 | element 12 |
| 22 | 30.903 | 10.31 | air |  |
| 23 | 16.415 | 4.1 | 1.497 / 81.54 | element 13, asphere |
| 24 | 946.366 | 0.2 | air | asphere |
| 25 | 63.794 | 2.2 | 1.51633 / 64.14 | element 14 |
| 26 | -106.816 | 0.37 | air |  |
| 27 | -215.224 | 1 | 1.79952 / 42.22 | element 15 |
| 28 | 17.756 | 4.45 | 1.51633 / 64.14 | element 16 |
| 29 | -82.977 | 0.65 | air | asphere |
| 30 | infinity | 4.57 | 1.51633 / 64.14 |  |
| 31 | infinity | 31.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -57.339 | 3.31527E-05 | -9.83234E-08 | 2.94267E-10 | -4.3304E-13 |
| 23 | -0.07 | -1.59829E-05 | -1.03495E-07 | -9.05368E-10 | 8.87364E-12 |
| 24 | -18595.299 | -3.05742E-05 | -4.23559E-07 | 2.62174E-09 | 5.67797E-13 |
| 29 | -101.899 | 5.71762E-05 | 7.60246E-07 | -3.41864E-09 | 9.322E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.28 | mm | 0.0571 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 34.68 | mm | 0.139 | printed | lens table of Example 4 in text.md |
| ih | image height of the chief ray, magnitude | 39.285 deg | 11.15 | mm | 0.223 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 13, 16, 22, 29 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.
