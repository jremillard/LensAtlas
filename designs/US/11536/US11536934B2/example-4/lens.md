# Camera lens, 13 elements, 24.17 mm, f/1.42

- lens: US11536934B2/example-4
- source: US11536934B2
- example: Example 4, in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.17
- f_number: 1.42
- half_field_deg: 41.83
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus having
the same". It has 13 elements and 3 aspheric surfaces. The focal length is 24.17 mm at f/1.42, with
a half field of 41.83 degrees.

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
- Half field: 41.83 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.928 | 1.5 | 1.497 / 81.6 | element 1 |
| 2 | 24.596 | 12.35 | air |  |
| 3 | -2212.76 | 1.8 | 1.437 / 95.1 | element 2 |
| 4 | 29.702 | 9.88 | air |  |
| 5 | -68.477 | 2 | 1.80809 / 22.8 | element 3 |
| 6 | 532.444 | 7.03 | 1.88202 / 37.2 | element 4 |
| 7 | -44.391 | 5 | air | asphere |
| 8 | 53.281 | 4.03 | 2.00069 / 25.5 | element 5 |
| 9 | 263.646 | 2 | air |  |
| 10 | 100 | 10 | 1.437 / 95.1 | element 6 |
| 11 | -40 | 2 | 1.64769 / 33.8 | element 7 |
| 12 | 26.278 | 4 | air |  |
| 13 | 35.528 | 11.19 | 1.55032 / 75.5 | element 8 |
| 14 | -35.595 | 0 | air |  |
| 15 | infinity | 2 | air | stop |
| 16 | 52.686 | 1.5 | 1.437 / 95.1 | element 9 |
| 17 | 31.79 | 10.26 | air |  |
| 18 | 36.504 | 3.53 | 1.72916 / 54.7 | element 10 |
| 19 | 81.01 | 2 | air |  |
| 20 | 50.233 | 2 | 1.90366 / 31.3 | element 11 |
| 21 | 26.769 | 6.71 | 1.497 / 81.6 | element 12 |
| 22 | -53.166 | 11.32 | air |  |
| 23 | -40 | 1.5 | 1.497 / 81.6 | element 13, asphere |
| 24 | -2000 | 9 | air | asphere |
| 25 | infinity | 1.6 | 1.5168 / 64.2 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 5.71246E-07 | 1.21825E-10 | -4.21716E-12 | 0 |
| 23 | 0 | -4.98667E-05 | 1.03329E-07 | -1.12065E-10 | 1.114E-13 |
| 24 | 0 | -1.40628E-05 | 6.57763E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.17 | mm | 0.0967 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 11.06 | mm | 0.0442 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 15, 17, 19 of the patent change with the object distance. The patent
  prints a second value for each of these spaces, but not how far away the object is. The lens is
  given at infinity only.
- For a near object three spaces change: d15 2.00 to 7.11, d17 10.26 to 3.16, d19 2.00 to 3.99. The
  distance of that object is not printed.
