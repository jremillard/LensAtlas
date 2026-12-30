# Camera lens, 14 elements, 34.99 mm, f/1.43

- lens: US11536934B2/example-7
- source: US11536934B2
- example: Example 7, in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.99
- f_number: 1.43
- half_field_deg: 31.73
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus having
the same". It has 14 elements and 3 aspheric surfaces. The focal length is 34.99 mm at f/1.43, with
a half field of 31.73 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.73 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.276 | 1.5 | 1.497 / 81.6 | element 1 |
| 2 | 25.58 | 7.86 | air |  |
| 3 | 95.325 | 1.8 | 1.437 / 95.1 | element 2 |
| 4 | 40.096 | 6.29 | air |  |
| 5 | -223.029 | 2 | 1.80809 / 22.8 | element 3 |
| 6 | 57.287 | 8.09 | 1.88202 / 37.2 | element 4 |
| 7 | -73.311 | 5 | air | asphere |
| 8 | 56.012 | 4.11 | 2.00069 / 25.5 | element 5 |
| 9 | 167.028 | 2 | air |  |
| 10 | 100 | 10 | 1.437 / 95.1 | element 6 |
| 11 | -48.284 | 2 | 1.64769 / 33.8 | element 7 |
| 12 | 38.54 | 4 | air |  |
| 13 | 69.805 | 10 | 1.55032 / 75.5 | element 8 |
| 14 | -39.476 | 0 | air |  |
| 15 | infinity | 2 | air | stop |
| 16 | 49.958 | 2.98 | 1.95906 / 17.5 | element 9 |
| 17 | 100 | 1.5 | 1.78466 / 29.9 | element 10 |
| 18 | 28.757 | 10.71 | air |  |
| 19 | 29.2 | 7.47 | 1.72916 / 54.7 | element 11 |
| 20 | -102.92 | 2 | air |  |
| 21 | 123.941 | 2 | 1.90366 / 31.3 | element 12 |
| 22 | 22.966 | 7.08 | 1.497 / 81.6 | element 13 |
| 23 | -500 | 9.25 | air |  |
| 24 | -25.629 | 1.5 | 1.497 / 81.6 | element 14, asphere |
| 25 | -148.405 | 9 | air | asphere |
| 26 | infinity | 1.6 | 1.5168 / 64.2 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 3.78728E-07 | -4.04098E-10 | -1.55464E-12 | 0 |
| 24 | 0 | -3.64515E-05 | -4.06368E-08 | 3.81507E-10 | -2.29968E-12 |
| 25 | 0 | -6.18765E-06 | 3.3366E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.99 | mm | 0.14 | printed | lens table of Example 7 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 11.06 | mm | 0.0442 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 15, 18, 20 of the patent change with the object distance. The patent
  prints a second value for each of these spaces, but not how far away the object is. The lens is
  given at infinity only.
- For a near object three spaces change: d15 2.00 to 6.92, d18 10.71 to 4.44, d20 2.00 to 3.35. The
  distance of that object is not printed.
- Abbe number of element 3: the text has "22,8", a comma instead of the point.
