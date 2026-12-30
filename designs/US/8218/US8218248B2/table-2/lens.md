# Zoom lens, 6 elements, 5.15 to 24.26 mm, f/2.88 to 6.07

- lens: US8218248B2/table-2
- source: US8218248B2
- example: TABLE-US-00002 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 24.26
- f_number: 2.88 to 6.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and imaging optical device
including the same". It has 6 elements and 6 aspheric surfaces. The focal length is 5.15 to 24.26 mm
at f/2.88 to 6.07. The table gives 3 positions.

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
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 5.15 | 2.88 | 15.144 | 5.167 | 2.35 | 0.45409 |
| 2 | 14.57 | 5.08 | 3.206 | 16.051 | 1.91 | 0.41546 |
| 3 | 24.26 | 6.07 | 0.636 | 26.344 | 1.33 | 0.40342 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.792 | 1 | 1.80470 / 40.90 | element 1, asphere |
| 2 | 5.697 | 2.32 | air | asphere |
| 3 | 10.104 | 1.528 | 1.94595 / 17.98 | element 2 |
| 4 | 18.412 | d4 | air |  |
| 5 | 6.131 | 1.65 | 1.49710 / 81.56 | element 3, asphere |
| 6 | -21.116 | 0.119 | air | asphere |
| 7 | 8.092 | 1.969 | 1.83481 / 42.72 | element 4 |
| 8 | -5.976 | 0.4 | 1.67270 / 32.17 | element 5 |
| 9 | 3.617 | 1.08 | air |  |
| 10 | infinity | d10 | air |  |
| 11 | 18.762 | 1.845 | 1.58313 / 59.46 | element 6, asphere |
| 12 | -17.649 | d12 | air | asphere |
| 13 | infinity | 0.8 | air |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.19313E-04 | 7.84036E-06 | -1.0337E-07 | 4.61724E-10 |
| 2 | -0.7929 | -1.24201E-04 | 4.04837E-06 | 3.69912E-07 | -7.82449E-09 |
| 5 | -1.6504 | -5.03618E-06 | -1.38917E-05 | -1.2562E-06 | 1.41548E-07 |
| 6 | 0 | 3.02132E-04 | -4.13807E-07 | -5.34812E-07 | 1.66857E-07 |
| 11 | 0 | 3.70888E-04 | -5.15475E-05 | 2.50056E-06 | -4.64811E-08 |
| 12 | 0 | 9.18641E-04 | -9.43428E-05 | 4.38505E-06 | -7.72964E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 14.57 | mm | 0.0583 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 24.26 | mm | 0.097 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table prints 0.7 for the last distance. The rays do not meet there at every position, so the
  paraxial focus is used here. The printed distance may be one of a cover glass, of one position
  only or of another focus setting.
