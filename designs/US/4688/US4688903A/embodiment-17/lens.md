# Camera lens, 4 elements, 100 mm, f/3.5

- lens: US4688903A/embodiment-17
- source: US4688903A
- example: Embodiment 17, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konishiroku Photo Industry Co., Ltd. from the patent "Wide angle lens". It has 4
elements and 2 aspheric surfaces. The focal length is 100 mm at f/3.5, with a half field of 31.7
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
- Half field: 31.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.44 | 8.93 | 1.6968 / 55.5 | element 1 |
| 2 | 65.259 | 3.53 | air |  |
| 3 | -88.843 | 2.35 | 1.567 / 34 | element 2 |
| 4 | 32.674 | 3.82 | air | asphere |
| 5 | 43.341 | 5.88 | 1.492 / 55 | element 3 |
| 6 | -51.088 | 21.63 | air |  |
| 7 | -16.549 | 5.73 | 1.567 / 34 | element 4 |
| 8 | -20.607 | 53.201714 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0.0333543 | -3.14012E-07 | -2.05342E-08 | 4.07069E-09 | -9.67727E-12 | 2.64024E-12 | -1.43852E-14 | 1.0940700000000002E-15 |
| 8 | -0.437028 | -4.06839E-06 | 6.517509999999999E-08 | -3.9497200000000004E-08 | -2.1988899999999998E-11 | 1.23884E-10 | 1.95126E-14 | -3.19975E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 17 in text.md |
| f_element1 | focal length of element 1 in air |  | 65.79 | mm | 0.526 | printed | lens table of Embodiment 17 in text.md |
| f_element4 | focal length of element 4 in air |  | -302.85 | mm | 2.42 | printed | lens table of Embodiment 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
