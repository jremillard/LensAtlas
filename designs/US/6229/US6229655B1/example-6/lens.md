# Zoom lens, 7 elements, 5.4 mm, f/2.74

- lens: US6229655B1/example-6
- source: US6229655B1
- example: Example 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.4
- f_number: 2.74
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 7 elements and 2
aspheric surfaces. The focal length is 5.4 mm at f/2.74.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.38 | 0.65 | 1.7545 / 51.57 | element 1 |
| 2 | 5.89 | 1.499 | air |  |
| 3 | 12.328 | 1.4 | 1.5251 / 56.38 | element 2, asphere |
| 4 | 5.632 | 1.632 | air |  |
| 5 | 7.068 | 1.753 | 1.84777 / 27.54 | element 3 |
| 6 | 10.246 | 10.406 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | 5.643 | 1.901 | 1.79073 / 46.15 | element 4 |
| 9 | -74.805 | 0.921 | air |  |
| 10 | -12.842 | 0.6 | 1.72145 / 25.5 | element 5 |
| 11 | 5.928 | 0.4 | air |  |
| 12 | 11.144 | 2.17 | 1.5251 / 56.38 | element 6, asphere |
| 13 | -9.099 | 1 | air |  |
| 14 | 11.107 | 3.164 | 1.5168 / 64.2 | element 7 |
| 15 | 56.703 | 0.796 | air |  |
| 16 | infinity | 3.4 | 1.54426 / 69.6 |  |
| 17 | infinity | 2.837828 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 3.8905E-04 | 2.4379E-06 | 3.8282E-07 |
| 12 | 0 | -1.3386E-03 | -1.1975E-05 | -5.3773E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.4 | mm | 0.051 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
