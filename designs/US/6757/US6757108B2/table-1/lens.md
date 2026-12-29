# Zoom lens, 8 elements, 29 mm, f/3.3

- lens: US6757108B2/table-1
- source: US6757108B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29
- f_number: 3.3
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 8 elements and one
aspheric surface. The focal length is 29 mm at f/3.3, with a half field of 38.2 degrees.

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
- Half field: 38.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.341 | 1.2 | 1.70154 / 41.2 | element 1 |
| 2 | 18.959 | 5.6 | air |  |
| 3 | 40.514 | 1 | 1.6485 / 53 | element 2 |
| 4 | 20.927 | 4.22 | air |  |
| 5 | 33.704 | 4.02 | 1.78472 / 25.7 | element 3 |
| 6 | 102.71 | 0.2 | air |  |
| 7 | 93.259 | 1.8 | 1.52538 / 56.3 | element 4 |
| 8 | 57.389 | 32.48 | air | asphere |
| 9 | 32.433 | 2.83 | 1.61272 / 58.7 | element 5 |
| 10 | -1700.364 | 0.1 | air |  |
| 11 | 21.428 | 3.08 | 1.61405 / 55 | element 6 |
| 12 | 80.609 | 2.83 | air |  |
| 13 | -143.585 | 6.75 | 1.71736 / 29.5 | element 7 |
| 14 | 16.357 | 1.04 | air |  |
| 15 | 29.457 | 5 | 1.51742 / 52.4 | element 8 |
| 16 | -35.348 | 44.983882 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -1.5736E-05 | -2.5379E-08 | 2.4583E-11 | -3.5828E-13 | 3.3124E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29 | mm | 0.116 | printed | lens table of Table 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 44.95 | mm | 0.18 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 8 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
