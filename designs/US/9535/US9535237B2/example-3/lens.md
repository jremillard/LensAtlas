# Zoom lens, 21 elements, 25 mm, f/2.8

- lens: US9535237B2/example-3
- source: US9535237B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 21 elements and 2 aspheric surfaces. The focal length is 25 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1310.28 | 4 | 1.741 / 52.6 | element 1 |
| 2 | 185.45 | 15.42 | 1.439 / 94.9 | element 2 |
| 3 | -491.24 | 0.15 | air |  |
| 4 | 114.03 | 22.92 | 1.439 / 94.9 | element 3 |
| 5 | -414.75 | 0.15 | air |  |
| 6 | 124.71 | 15.28 | 1.439 / 94.9 | element 4 |
| 7 | -1081.75 | 3.65 | 1.72 / 34.7 | element 5 |
| 8 | -463.2 | 6.85 | air |  |
| 9 | -259.08 | 4 | 1.741 / 52.6 | element 6 |
| 10 | 259.49 | 0.28 | air |  |
| 11 | 681.32 | 1.5 | 1.883 / 40.8 | element 7, asphere |
| 12 | 28.95 | 3 | air |  |
| 13 | 43.79 | 7.99 | 1.801 / 35 | element 8 |
| 14 | -1833.05 | 5 | air |  |
| 15 | -42.4 | 3 | 1.497 / 81.5 | element 9 |
| 16 | 27.21 | 10 | 1.573 / 57.7 | element 10 |
| 17 | -129.47 | 77.07 | air |  |
| 18 | 56.27 | 5 | 1.532 / 48.8 | element 11, asphere |
| 19 | -184.94 | 1.66 | air |  |
| 20 | -34.08 | 1 | 1.497 / 81.5 | element 12 |
| 21 | 20.23 | 3.18 | 1.573 / 57.7 | element 13 |
| 22 | 33.79 | 60.98 | air |  |
| 23 | infinity | 0.15 | air | stop |
| 24 | 49.87 | 5 | 1.618 / 63.3 | element 14 |
| 25 | -193.54 | 0.15 | air |  |
| 26 | 46.71 | 5.36 | 1.497 / 81.5 | element 15 |
| 27 | -51.25 | 1.4 | 1.573 / 57.7 | element 16 |
| 28 | 44.59 | 40 | air |  |
| 29 | 49.65 | 6.65 | 1.439 / 94.9 | element 17 |
| 30 | -24.36 | 1.6 | 1.740999 / 52.6 | element 18 |
| 31 | -215.43 | 0.15 | air |  |
| 32 | 18.44 | 8 | 1.497 / 81.5 | element 19 |
| 33 | 136.43 | 3 | 1.54 / 59.5 | element 20 |
| 34 | 14.45 | 20.93 | air |  |
| 35 | 51.73 | 7 | 1.564 / 60.7 | element 21 |
| 36 | -44.51 | 0.15 | air |  |
| 37 | infinity | 30 | 1.603 / 38 |  |
| 38 | infinity | 16.2 | 1.516 / 64.1 |  |
| 39 | infinity | 0.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 11 | 0 | 2.67E-06 | 4.88E-10 | -1.72E-12 | 3.48E-15 | -3.08E-18 |
| 18 | 0 | 7.37E-06 | 9.58E-09 | -2.91E-11 | 5.44E-13 | -2.08E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25 | mm | 0.1 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 10, 17, 22 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
- The patent prints two more settings (111.6 and 495.6 mm). With its spaces the image moves by 1 and
  20 mm, so a number of the table is wrong. No single digit was found that explains it. The lens is
  made for infrared light from 1050 to 1700 nm; the indices are those of the d line.
