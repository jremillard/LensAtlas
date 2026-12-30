# Camera lens, 5 elements, 7.92 mm, f/2.83

- lens: US7440196B2/example-7
- source: US7440196B2
- example: Example 7, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.92
- f_number: 2.83
- half_field_deg: 29.88
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Imaging Corp. from the patent "Image forming optical system and image
pickup apparatus using the same". It has 5 elements and 2 aspheric surfaces. The focal length is
7.92 mm at f/2.83, with a half field of 29.88 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.875 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.051 | 0.58 | 1.48749 / 70.23 | element 1 |
| 2 | 6.6 | 0.25 | air |  |
| 3 | 16.012 | 1.11 | 2.0033 / 28.27 | element 2 |
| 4 | -9.243 | 0.2 | air |  |
| 5 | infinity | 0.09 | air | stop |
| 6 | 5.618 | 1.93 | 1.816 / 46.62 | element 3 |
| 7 | -2.988 | 0.69 | 1.80518 / 25.42 | element 4 |
| 8 | 4.126 | 2.47 | air |  |
| 9 | -24.749 | 2.25 | 1.8061 / 40.92 | element 5, asphere |
| 10 | -5.211 | 4.04 | air | asphere |
| 11 | infinity | 1 | 1.51633 / 64.14 |  |
| 12 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -5.60513E-04 | -2.7438E-05 | -9.90355E-06 | 6.5188E-07 |
| 10 | -5.136 | -3.97226E-03 | 1.37419E-04 | -8.28926E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.92 | mm | 0.0317 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
