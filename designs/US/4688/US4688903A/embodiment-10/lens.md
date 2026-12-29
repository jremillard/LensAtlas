# Camera lens, 4 elements, 100 mm, f/3.5

- lens: US4688903A/embodiment-10
- source: US4688903A
- example: Embodiment 10, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 31.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konishiroku Photo Industry Co., Ltd. from the patent "Wide angle lens". It has 4
elements and 2 aspheric surfaces. The focal length is 100 mm at f/3.5, with a half field of 31.9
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
- Half field: 31.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.056 | 10.59 | 1.6968 / 55.5 | element 1 |
| 2 | 64.537 | 3.53 | air |  |
| 3 | -87.13 | 2.35 | 1.567 / 34 | element 2, asphere |
| 4 | 32.677 | 3.55 | air |  |
| 5 | 43.107 | 5 | 1.492 / 55 | element 3 |
| 6 | -50.395 | 21.44 | air |  |
| 7 | -16.768 | 5.82 | 1.567 / 34 | element 4 |
| 8 | -20.594 | 52.405712 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.018871500000000003 | -7.59623E-07 | 7.00775E-08 | -2.91667E-09 | -7.563669999999999E-11 | 2.63583E-13 | 1.0005999999999999E-13 | 4.13704E-15 |
| 8 | -0.188774 | -3.1318599999999998E-06 | 7.53868E-07 | -7.92214E-08 | 7.05623E-10 | 1.23128E-10 | 1.95651E-12 | -3.15609E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 10 in text.md |
| f_element1 | focal length of element 1 in air |  | 67.57 | mm | 0.541 | printed | lens table of Embodiment 10 in text.md |
| f_element4 | focal length of element 4 in air |  | -353.98 | mm | 2.83 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
