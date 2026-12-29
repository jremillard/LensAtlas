# Camera lens, 4 elements, 100 mm, f/3.5

- lens: US4688903A/embodiment-11
- source: US4688903A
- example: Embodiment 11, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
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

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.198 | 12.85 | 1.6968 / 55.5 | element 1 |
| 2 | 51.861 | 3.53 | air |  |
| 3 | -165.831 | 2.35 | 1.567 / 34 | element 2, asphere |
| 4 | 23.655 | 2.43 | air |  |
| 5 | 34.088 | 8.11 | 1.492 / 55 | element 3 |
| 6 | -59.494 | 22.72 | air |  |
| 7 | -15.95 | 4.71 | 1.567 / 34 | element 4 |
| 8 | -17.94 | 47.699377 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.138788 | -3.7274699999999995E-06 | 2.2050999999999998E-07 | -1.5356700000000001E-09 | -1.1415200000000002E-10 | -1.92405E-12 | 2.93642E-14 | 2.2760200000000003E-15 |
| 8 | -0.06697020000000001 | -1.8045299999999998E-06 | 7.57435E-07 | -7.699E-08 | 8.38416E-10 | 1.28009E-10 | 2.11799E-12 | -3.0951499999999997E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 11 in text.md |
| f_element1 | focal length of element 1 in air |  | 67.57 | mm | 0.541 | printed | lens table of Embodiment 11 in text.md |
| f_element4 | focal length of element 4 in air |  | -1760.98 | mm | 14.1 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
