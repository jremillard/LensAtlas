# Zoom lens, 16 elements, 14.28 mm, f/3.63

- lens: US8218245B2/example-1
- source: US8218245B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.28
- f_number: 3.63
- half_field_deg: 39.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens". It has 16 elements and 4 aspheric
surfaces. The focal length is 14.28 mm at f/3.63, with a half field of 39.45 degrees.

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
- Half field: 39.445 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.618 | 2.65 | 1.85026 / 32.27 | element 1 |
| 2 | 56.548 | 0.45 | air |  |
| 3 | 58.731 | 6.5 | 1.497 / 81.54 | element 2 |
| 4 | 1683.67 | 0.2 | air |  |
| 5 | 52.533 | 5.2 | 1.497 / 81.54 | element 3 |
| 6 | 273.171 | 1 | air |  |
| 7 | 90.806 | 0.08 | 1.5194 / 51.94 | element 4, asphere |
| 8 | 63.573 | 1.4 | 1.883 / 40.76 | element 5 |
| 9 | 13.049 | 6.48 | air |  |
| 10 | -27.461 | 1.05 | 1.60311 / 60.64 | element 6 |
| 11 | 40.669 | 0.2 | air |  |
| 12 | 40.595 | 4.2 | 1.68893 / 31.07 | element 7 |
| 13 | -28.664 | 2.7 | air |  |
| 14 | -19.208 | 1 | 1.6968 / 55.53 | element 8 |
| 15 | 19.938 | 3.1 | 1.801 / 34.97 | element 9 |
| 16 | -132.991 | 21.43 | air |  |
| 17 | infinity | 1.5 | air | stop |
| 18 | 28.9 | 3 | 1.497 / 81.54 | element 10 |
| 19 | -83.043 | 0.2 | air |  |
| 20 | 22.359 | 5.45 | 1.58267 / 46.42 | element 11 |
| 21 | -22.265 | 1 | 1.8061 / 40.92 | element 12 |
| 22 | 27.235 | 7.76 | air |  |
| 23 | 20.229 | 4.79 | 1.497 / 81.54 | element 13, asphere |
| 24 | -31.055 | 0.2 | air | asphere |
| 25 | -52.455 | 1.93 | 1.497 / 81.54 | element 14 |
| 26 | -33.376 | 0.2 | air |  |
| 27 | 119.322 | 1 | 1.7859 / 44.2 | element 15 |
| 28 | 12.871 | 4.6 | 1.51633 / 64.14 | element 16 |
| 29 | 339.93 | 0.41 | air | asphere |
| 30 | infinity | 4.57 | 1.51633 / 64.14 |  |
| 31 | infinity | 31.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -130 | 4.529E-05 | -2.36519E-07 | 9.84174E-10 | -1.91016E-12 |
| 23 | -0.858 | -2.868E-05 | -2.37382E-07 | -7.90089E-11 | 3.4739E-12 |
| 24 | 0 | -8.53186E-06 | -3.03923E-07 | 1.88936E-09 | -5.94955E-12 |
| 29 | 0 | 1.96597E-05 | 1.79997E-07 | -3.9362E-09 | 7.29692E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.28 | mm | 0.0571 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 34.42 | mm | 0.138 | printed | lens table of Example 1 in text.md |
| ih | image height of the chief ray, magnitude | 39.445 deg | 11.15 | mm | 0.223 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 13, 16, 22, 29 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.
