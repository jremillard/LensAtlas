# Zoom lens, 16 elements, 14.28 mm, f/3.64

- lens: US8218245B2/example-3
- source: US8218245B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.28
- f_number: 3.64
- half_field_deg: 39.37
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens". It has 16 elements and 4 aspheric
surfaces. The focal length is 14.28 mm at f/3.64, with a half field of 39.37 degrees.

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
- Half field: 39.365 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.239 | 2.65 | 1.85026 / 32.27 | element 1 |
| 2 | 60.469 | 0.44 | air |  |
| 3 | 62.839 | 6.3 | 1.497 / 81.54 | element 2 |
| 4 | -5475.194 | 0.2 | air |  |
| 5 | 53.62 | 5.4 | 1.497 / 81.54 | element 3 |
| 6 | 291.069 | 1.98 | air |  |
| 7 | 2010.515 | 0.08 | 1.5194 / 51.94 | element 4, asphere |
| 8 | 100.887 | 1.4 | 1.883 / 40.76 | element 5 |
| 9 | 13.434 | 5.9 | air |  |
| 10 | -28.783 | 1.05 | 1.6968 / 55.53 | element 6 |
| 11 | 13.498 | 0.01 | 1.56384 / 60.7 | element 7 |
| 12 | 13.498 | 6 | 1.79504 / 28.57 | element 8 |
| 13 | -39.705 | 1.87 | air |  |
| 14 | -15.375 | 1 | 1.6779 / 50.72 | element 9 |
| 15 | -27.19 | 19.82 | air |  |
| 16 | infinity | 1.94 | air | stop |
| 17 | 28.982 | 3.1 | 1.497 / 81.54 | element 10 |
| 18 | -66.731 | 0.2 | air |  |
| 19 | 35.615 | 4.67 | 1.58313 / 59.38 | element 11 |
| 20 | -18.545 | 1 | 1.804 / 46.57 | element 12 |
| 21 | 43.986 | 11.42 | air |  |
| 22 | 19.53 | 4.1 | 1.497 / 81.54 | element 13, asphere |
| 23 | -48.815 | 2.1 | air | asphere |
| 24 | -50.523 | 1.69 | 1.51633 / 64.14 | element 14 |
| 25 | -30.895 | 0.22 | air |  |
| 26 | 88.144 | 1 | 1.788 / 47.37 | element 15 |
| 27 | 12.117 | 5.5 | 1.51633 / 64.14 | element 16 |
| 28 | -260.135 | 0.68 | air | asphere |
| 29 | infinity | 4.57 | 1.51633 / 64.14 |  |
| 30 | infinity | 31.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -99.589 | 3.84229E-05 | -1.00234E-07 | 3.42734E-10 | -3.08633E-13 |
| 22 | -0.41 | -2.51348E-05 | -1.8793E-07 | 1.09632E-09 | -2.41077E-12 |
| 23 | 0.921 | -1.0955E-05 | -1.7721E-07 | 1.69378E-09 | -4.47773E-12 |
| 28 | 13.187 | 2.29188E-05 | 7.74416E-09 | -7.09982E-10 | -7.88007E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.28 | mm | 0.0571 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 34.68 | mm | 0.139 | printed | lens table of Example 3 in text.md |
| ih | image height of the chief ray, magnitude | 39.365 deg | 11.15 | mm | 0.223 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 15, 21, 28 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
