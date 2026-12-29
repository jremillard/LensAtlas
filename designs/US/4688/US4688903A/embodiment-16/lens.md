# Camera lens, 4 elements, 100 mm, f/3.5

- lens: US4688903A/embodiment-16
- source: US4688903A
- example: Embodiment 16, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 31.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konishiroku Photo Industry Co., Ltd. from the patent "Wide angle lens". It has 4
elements and 2 aspheric surfaces. The focal length is 100 mm at f/3.5, with a half field of 31.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.092 | 12.35 | 1.58913 / 61 | element 1 |
| 2 | 64.503 | 3.82 | air |  |
| 3 | -132.105 | 2.94 | 1.567 / 34 | element 2 |
| 4 | 29.376 | 2.94 | air | asphere |
| 5 | 56.598 | 5.29 | 1.492 / 55 | element 3 |
| 6 | -52.37 | 21.18 | air |  |
| 7 | -14.531 | 5.29 | 1.567 / 34 | element 4 |
| 8 | -16.855 | 49.115346 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 |
|---|---|---|---|---|---|
| 4 | 0 | 1.48313E-07 | 3.48878E-09 | -1.74313E-11 | -2.31416E-14 |
| 8 | -1.0396294 | -7.92407E-08 | -2.31692E-09 | 2.42945E-11 | -4.86672E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 16 in text.md |
| f_element1 | focal length of element 1 in air |  | 62.45 | mm | 0.5 | printed | lens table of Embodiment 16 in text.md |
| f_element4 | focal length of element 4 in air |  | -1058.24 | mm | 8.47 | printed | lens table of Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
