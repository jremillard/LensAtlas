# Zoom lens, 12 elements, 36.2 mm, f/4.63

- lens: US4983027A/embodiment-14
- source: US4983027A
- example: Embodiment 14, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.2
- f_number: 4.63
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system with a high
zoom ratio". It has 12 elements and 7 aspheric surfaces. The focal length is 36.2 mm at f/4.63.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.696 | 1.5 | 1.84666 / 23.83 | element 1 |
| 2 | 38.698 | 3.1 | 1.5168 / 64.2 | element 2 |
| 3 | -430.048 | 0.15 | air |  |
| 4 | 25.615 | 2.8 | 1.5168 / 64.2 | element 3 |
| 5 | 45.867 | 34.547 | air |  |
| 6 | -47.839 | 1.1 | 1.7725 / 49.77 | element 4 |
| 7 | 10.635 | 0.769 | air |  |
| 8 | 10.846 | 2 | 1.70055 / 27.58 | element 5 |
| 9 | -83.303 | 1 | 1.7725 / 49.77 | element 6 |
| 10 | 30.98 | 2.998 | air | asphere |
| 11 | 69.968 | 1.6 | 1.4914 / 57.82 | element 7, asphere |
| 12 | -22.206 | 0.267 | air | asphere |
| 13 | -81.132 | 1 | 1.84666 / 23.83 | element 8 |
| 14 | 25.136 | 1.528 | air |  |
| 15 | 30.699 | 4 | 1.5168 / 64.2 | element 9 |
| 16 | -9.152 | 2.511 | air | asphere |
| 17 | 19.378 | 2.2 | 1.4914 / 57.82 | element 10, asphere |
| 18 | -16.169 | 3.001 | air | asphere |
| 19 | -10.946 | 1.5 | 1.7725 / 49.77 | element 11 |
| 20 | 67.858 | 3.5 | 1.75 / 25.14 | element 12, asphere |
| 21 | -72.316 | 4.395855 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | -2.5261E-04 | 1.3264E-06 | -1.4389E-07 | -7.782E-11 | -3.0283E-12 |
| 11 | 0 | -4.1683E-04 | -5.0878E-07 | -1.8541E-07 | -2.329E-10 | 2.5902E-12 |
| 12 | 0 | -1.6191E-04 | -5.3868E-07 | -2.3356E-08 | 1.8726E-11 | 1.4335E-12 |
| 16 | 0 | -7.3124E-05 | 4.6162E-07 | -1.325E-08 | 1.7648E-10 | -8.2995E-13 |
| 17 | 0 | 1.0052E-04 | 1.1213E-08 | 6.68E-09 | -9.1648E-11 | 6.8257E-13 |
| 18 | 0 | 7.5563E-05 | -6.7184E-07 | 3.0595E-08 | -3.9646E-10 | 2.2223E-12 |
| 20 | 0 | 6.294E-05 | 1.2447E-07 | 3.9834E-10 | -9.9231E-12 | 2.3279E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.2 | mm | 0.145 | printed | lens table of Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 17 is printed as -19.378 and taken as 19.378. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  and the sharpest picture.
