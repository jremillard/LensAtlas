# Zoom lens, 7 elements, 21.7 mm, f/5.1

- lens: US6038083A/embodiment-3
- source: US6038083A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.7
- f_number: 5.1
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Compact zoom lens". It has 7 elements
and 5 aspheric surfaces. The focal length is 21.7 mm at f/5.1, with a half field of 38.2 degrees.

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
- Half field: 38.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.889 | 1.47 | 1.84665 / 23.9 | element 1 |
| 2 | -16.468 | 0.1 | air |  |
| 3 | 22.635 | 2.37 | 1.49251 / 58.7 | element 2, asphere |
| 4 | 116.515 | 3.87 | air | asphere |
| 5 | -65.271 | 1.79 | 1.50226 / 69.5 | element 3 |
| 6 | -28.153 | 0.1 | air |  |
| 7 | 23.98 | 2.59 | 1.49577 / 81.6 | element 4 |
| 8 | -16.027 | 7.02 | air | asphere |
| 9 | -14.658 | 1.45 | 1.49023 / 57.5 | element 5, asphere |
| 10 | -22.323 | 0.1 | air | asphere |
| 11 | -250.18 | 1.6 | 1.80518 / 25.5 | element 6 |
| 12 | -42.46 | 3.34 | air |  |
| 13 | -8.533 | 1.07 | 1.8155 / 44.4 | element 7 |
| 14 | -55.926 | 4.218173 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 1.3759 | -9.3012E-05 | 1.5671E-06 | 1.52452E-08 | -3.54541E-10 |
| 4 | 0.39956 | -3.3959E-05 | 3.7647E-06 | -1.68889E-08 | 6.32491E-10 |
| 8 | 3.80057 | 1.62176E-04 | 2.50053E-06 | -3.44075E-08 | 4.49765E-10 |
| 9 | 1.9848 | 6.72103E-04 | -6.64761E-07 | -3.08624E-08 | 5.26069E-10 |
| 10 | 7.23464 | 5.08419E-04 | -1.96693E-06 | -1.57432E-08 | 4.5702E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.7 | mm | 0.0868 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 8 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
