# Zoom lens, 8 elements, 29.2 to 76.5 mm, f/4.1 to 5.8

- lens: US5659428A/table-3
- source: US5659428A
- example: Table 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.2 to 76.5
- f_number: 4.1 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co. Ltd. from the patent "Zoom lens system". It has 8 elements and one
aspheric surface. The focal length is 29.2 to 76.5 mm at f/4.1 to 5.8. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d15 |
|---|---|---|---|---|---|
| 1 | 29.2 | 4.1 | not given | 41.232 | 42.725091 |
| 2 | 41 | 4.8 | not given | 23.855 | 51.78171 |
| 3 | 76.5 | 5.8 | not given | 3.9 | 79.028558 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.392 | 1.5 | 1.77551 / 37.9 | element 1 |
| 2 | 22.92 | 4.4 | air |  |
| 3 | 46.082 | 1.45 | 1.713 / 53.93 | element 2 |
| 4 | 19.322 | 3.8 | air |  |
| 5 | 25.007 | 5.6 | 1.67339 / 29.25 | element 3 |
| 6 | 80.909 | 0.05 | 1.5179 / 52.31 | element 4 |
| 7 | 54.506 | d7 | air | asphere |
| 8 | 24.891 | 4.05 | 1.58913 / 61.11 | element 5 |
| 9 | -85.435 | 0.16 | air |  |
| 10 | 19.125 | 3.45 | 1.5168 / 64.2 | element 6 |
| 11 | 122.331 | 1.82 | air |  |
| 12 | -59.023 | 4.55 | 1.80741 / 31.59 | element 7 |
| 13 | 17.358 | 2.45 | air |  |
| 14 | 4379.433 | 2.45 | 1.59551 / 39.22 | element 8 |
| 15 | -24.988 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -9.988E-06 | 6.1836E-09 | -2.0792E-10 | 7.322E-13 | -1.3569E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.2 | mm | 0.117 | printed | lens table of Table 3 in text.md |
| f_2 | focal length | position 2 | 41 | mm | 0.164 | printed | lens table of Table 3 in text.md |
| f_3 | focal length | position 3 | 76.5 | mm | 0.306 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
