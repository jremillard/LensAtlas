# Zoom lens, 8 elements, 29 mm, f/3.3

- lens: US6757108B2/embodiment-1-lens-table-4
- source: US6757108B2
- example: Embodiment 1 lens table 4, in text.md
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
| 1 | 47.844 | 1.2 | 1.70154 / 41.2 | element 1 |
| 2 | 18.707 | 5.66 | air |  |
| 3 | 39.07 | 1 | 1.6485 / 53 | element 2 |
| 4 | 20.897 | 4.4 | air |  |
| 5 | 33.504 | 4.04 | 1.78472 / 25.7 | element 3 |
| 6 | 101.702 | 0.7 | air |  |
| 7 | 147.257 | 1.2 | 1.52538 / 56.3 | element 4 |
| 8 | 63.661 | 32.05 | air | asphere |
| 9 | 31.958 | 2.88 | 1.61272 / 58.7 | element 5 |
| 10 | -1198.558 | 0.1 | air |  |
| 11 | 21.794 | 3.07 | 1.61405 / 55 | element 6 |
| 12 | 85.23 | 2.82 | air |  |
| 13 | -136.955 | 6.93 | 1.71736 / 29.5 | element 7 |
| 14 | 16.359 | 1.08 | air |  |
| 15 | 29.478 | 5 | 1.51742 / 52.4 | element 8 |
| 16 | -35.372 | 44.742809 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -1.5075E-05 | -2.9128E-08 | 4.8383E-11 | -3.7091E-13 | 2.516E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29 | mm | 0.116 | printed | lens table of Embodiment 1 lens table 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 44.75 | mm | 0.179 | printed | lens table of Embodiment 1 lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 8 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
