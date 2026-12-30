# Camera lens, 7 elements, 3.7 mm, f/2.8

- lens: US6900947B2/example-1
- source: US6900947B2
- example: Example 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.7
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Co., Ltd. from the patent "Imaging lens device". It has 7 elements and 2
aspheric surfaces. The focal length is 3.7 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.705 | 0.8 | 1.77377 / 47.17 | element 1 |
| 2 | 3.391 | 1.322 | air | asphere |
| 3 | 5.368 | 1.754 | 1.84666 / 23.78 | element 2 |
| 4 | 8.849 | 11.278 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 25.241 | 0.8 | 1.48749 / 70.44 | element 3, asphere |
| 7 | 3.517 | 1.317 | 1.8061 / 40.72 | element 4 |
| 8 | -108.976 | 0.902 | 1.84666 / 23.78 | element 5 |
| 9 | 5.054 | 0.38 | air |  |
| 10 | 7.436 | 1.683 | 1.48749 / 70.44 | element 6 |
| 11 | -4.738 | 3.38 | air |  |
| 12 | 10.056 | 1.148 | 1.618 / 63.39 | element 7 |
| 13 | 59.062 | 3.236 | air |  |
| 14 | infinity | 1.7 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.225993 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.8053 | 1.162E-03 | 9.5462E-06 | 2.0237E-06 | -2.884E-08 | 0 |
| 6 | -204.29 | -8.3358E-04 | -3.1617E-04 | -1.2511E-05 | 1.5435E-05 | -3.546E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
