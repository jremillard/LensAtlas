# Zoom lens, 16 elements, 14.28 mm, f/3.64

- lens: US8218245B2/example-2
- source: US8218245B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.28
- f_number: 3.64
- half_field_deg: 39.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens". It has 16 elements and 4 aspheric
surfaces. The focal length is 14.28 mm at f/3.64, with a half field of 39.45 degrees.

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
- Half field: 39.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.328 | 2.65 | 1.85026 / 32.27 | element 1 |
| 2 | 45.436 | 0.25 | air |  |
| 3 | 45.25 | 7 | 1.497 / 81.54 | element 2 |
| 4 | 299.8 | 0.2 | air |  |
| 5 | 63.176 | 4.7 | 1.497 / 81.54 | element 3 |
| 6 | 335.857 | 1.5 | air |  |
| 7 | 481.667 | 0.08 | 1.5194 / 51.94 | element 4, asphere |
| 8 | 86.862 | 1.4 | 1.883 / 40.76 | element 5 |
| 9 | 13.436 | 5.9 | air |  |
| 10 | -28.537 | 1.05 | 1.6968 / 55.53 | element 6 |
| 11 | 13.637 | 0.01 | 1.56384 / 60.7 | element 7 |
| 12 | 13.637 | 6 | 1.79504 / 28.57 | element 8 |
| 13 | -40.799 | 1.89 | air |  |
| 14 | -15.262 | 1 | 1.65844 / 50.88 | element 9 |
| 15 | -27.963 | 20.87 | air |  |
| 16 | infinity | 1.51 | air | stop |
| 17 | 30.272 | 3 | 1.497 / 81.54 | element 10 |
| 18 | -62.692 | 0.2 | air |  |
| 19 | 34.297 | 4.64 | 1.58313 / 59.38 | element 11 |
| 20 | -19.038 | 1 | 1.804 / 46.57 | element 12 |
| 21 | 44.212 | 11.38 | air |  |
| 22 | 20.025 | 3.89 | 1.497 / 81.54 | element 13, asphere |
| 23 | -60.938 | 1.5 | air | asphere |
| 24 | -65.716 | 2.84 | 1.51633 / 64.14 | element 14 |
| 25 | -31.116 | 0.27 | air |  |
| 26 | 90.045 | 1 | 1.788 / 47.37 | element 15 |
| 27 | 12.216 | 5.5 | 1.51633 / 64.14 | element 16 |
| 28 | -234.323 | 0.34 | air | asphere |
| 29 | infinity | 4.57 | 1.51633 / 64.14 |  |
| 30 | infinity | 31.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -8.762 | 3.71514E-05 | -1.08617E-07 | 4.69314E-10 | -5.72623E-13 |
| 22 | -0.419 | -2.44119E-05 | -1.87312E-07 | 1.09982E-09 | -3.0075E-12 |
| 23 | 0.86 | -1.09348E-05 | -1.78033E-07 | 1.65893E-09 | -4.96813E-12 |
| 28 | 214.764 | 2.20719E-05 | 4.36036E-09 | -5.94779E-10 | -7.55665E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.28 | mm | 0.0571 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 34.37 | mm | 0.137 | printed | lens table of Example 2 in text.md |
| ih | image height of the chief ray, magnitude | 39.45 deg | 11.15 | mm | 0.223 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 15, 21, 28 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
