# Zoom lens, 8 elements, 6.61 mm, f/3.26

- lens: US7764438B2/example-3
- source: US7764438B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.61
- f_number: 3.26
- half_field_deg: 31.52
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 8 elements and 6 aspheric surfaces. The focal length is 6.61 mm at f/3.26,
with a half field of 31.52 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.52 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.078 | 1.1 | 1.92286 / 20.88 | element 1 |
| 2 | 14.113 | 3.15 | 1.58313 / 59.46 | element 2 |
| 3 | -58.921 | 0.77 | air | asphere |
| 4 | -18.603 | 0.9 | 1.8061 / 40.88 | element 3, asphere |
| 5 | 4.824 | 0.918 | air | asphere |
| 6 | 6.775 | 2 | 1.92286 / 18.9 | element 4 |
| 7 | 12.917 | 9.942 | air |  |
| 8 | infinity | 0.1 | air | stop |
| 9 | 5.507 | 1.7 | 1.58313 / 59.46 | element 5, asphere |
| 10 | -8.65 | 0.1 | air | asphere |
| 11 | 18.628 | 1.9 | 1.834 / 37.16 | element 6 |
| 12 | -4.831 | 0.5 | 1.69895 / 30.13 | element 7 |
| 13 | 3.538 | 0.8 | air |  |
| 14 | infinity | 3.15 | air |  |
| 15 | 22.547 | 2.1 | 1.58313 / 59.46 | element 8, asphere |
| 16 | -14.889 | 3.797 | air |  |
| 17 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.54 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.95518E-05 | 3.57791E-08 | -1.67912E-09 | 1.69933E-11 |
| 4 | 0 | 2.67251E-04 | 3.47099E-06 | -1.96142E-07 | 2.74842E-09 |
| 5 | -2.442 | 2.15214E-03 | -9.21729E-06 | 1.17029E-07 | 1.59779E-08 |
| 9 | -3.649 | -3.50628E-05 | -1.35947E-04 | -1.65657E-05 | -3.41534E-06 |
| 10 | 0 | -6.78892E-04 | 1.04973E-06 | -4.11558E-05 | 0 |
| 15 | -20.528 | 2.62461E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.61 | mm | 0.0264 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 3, 7, 14, 16 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
