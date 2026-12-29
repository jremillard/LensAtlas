# Camera lens, 4 elements, 100 mm, f/4

- lens: US4688903A/embodiment-19
- source: US4688903A
- example: Embodiment 19, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konishiroku Photo Industry Co., Ltd. from the patent "Wide angle lens". It has 4
elements and 2 aspheric surfaces. The focal length is 100 mm at f/4, with a half field of 32
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.015 | 9.47 | 1.6968 / 55.5 | element 1 |
| 2 | 56.991 | 3.53 | air |  |
| 3 | -121.48 | 2.35 | 1.567 / 34 | element 2 |
| 4 | 27.786 | 3.59 | air | asphere |
| 5 | 37.352 | 7.35 | 1.492 / 55 | element 3 |
| 6 | -57.592 | 21.61 | air |  |
| 7 | -16.695 | 5.44 | 1.567 / 34 | element 4 |
| 8 | -20.454 | 51.022448 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A1 | A2 | A3 | A4 | A5 | A6 | A7 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0.084519 | 6.63372E-07 | -3.74E-08 | 3.31001E-09 | -5.77508E-11 | 7.5938E-13 | -6.16511E-14 | -2.84727E-16 |
| 8 | -0.91385 | -1.25898E-05 | 1.87805E-07 | -4.59852E-08 | -2.99232E-10 | 1.20101E-10 | 4.5732E-14 | -3.19917E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
