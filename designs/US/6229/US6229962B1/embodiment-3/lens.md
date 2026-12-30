# Zoom lens, 11 elements, 5.212 mm, f/2.8

- lens: US6229962B1/embodiment-3
- source: US6229962B1
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.212
- f_number: 2.8
- half_field_deg: 39.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens and camera using the same". It
has 11 elements and 2 aspheric surfaces. The focal length is 5.212 mm at f/2.8, with a half field of
39.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 184.868 | 2.77 | 1.80518 / 25.42 | element 1 |
| 2 | 53.603 | 9.64 | 1.60311 / 60.64 | element 2 |
| 3 | -220.552 | 0.1 | air |  |
| 4 | 45.836 | 5.46 | 1.79952 / 42.22 | element 3 |
| 5 | 114.863 | 1 | air |  |
| 6 | 107.869 | 1 | 1.7725 / 49.6 | element 4 |
| 7 | 9.487 | 6.2 | air |  |
| 8 | -63.336 | 1.01 | 1.816 / 46.62 | element 5 |
| 9 | 18.195 | 0.1 | air |  |
| 10 | 15.698 | 3.9 | 1.84666 / 23.78 | element 6, asphere |
| 11 | 245.211 | 30.1 | air |  |
| 12 | infinity | 2 | air | stop |
| 13 | -9.085 | 1 | 1.7725 / 49.6 | element 7 |
| 14 | -14.115 | 4.68 | air |  |
| 15 | 18.568 | 2 | 1.80518 / 25.42 | element 8 |
| 16 | 20.922 | 0.51 | air |  |
| 17 | 32.738 | 3.5 | 1.63854 / 55.38 | element 9 |
| 18 | -22.043 | 2.5 | air | asphere |
| 19 | 26.672 | 1 | 1.84666 / 23.78 | element 10 |
| 20 | 10.566 | 9.28 | 1.60311 / 60.64 | element 11 |
| 21 | -28.506 | 17.625928 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 2.19678E-05 | -6.54588E-08 | 2.08452E-09 | -2.6828E-11 |
| 18 | 0 | 5.42704E-05 | 4.1634E-07 | -7.58263E-09 | 5.76592E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.212 | mm | 0.0208 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 11, 12, 14 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
