# Zoom lens, 5 elements, 4.5 mm, f/3.5

- lens: US7177096B2/embodiment-7
- source: US7177096B2
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- f_number: 3.5
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 4.5 mm at f/3.5, with a half field of 36.5 degrees.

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
- Half field: 36.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | 1.883 / 40.8 | element 1 |
| 2 | 4.077 | 1.25 | air |  |
| 3 | 10.235 | 0.82 | 1.84666 / 23.8 | element 2, asphere |
| 4 | 165.059 | 8.58 | air | asphere |
| 5 | 3.696 | 1.11 | 1.83399 / 45.2 | element 3, asphere |
| 6 | 125 | 1.4 | 1.8033 / 29.2 | element 4 |
| 7 | 2.678 | 1.4 | 1.58636 / 60.9 | element 5 |
| 8 | 21.275 | 5.3 | air | asphere |
| 9 | infinity | 0.9 | 1.51633 / 64.1 |  |
| 10 | infinity | 1.021694 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 3.536E-04 | -2.0937E-04 | 0 |
| 4 | 0 | -5.6064E-04 | -2.3605E-04 | 0 |
| 5 | 0 | -2.3869E-04 | -3.7466E-05 | 0 |
| 8 | 0 | 7.9475E-03 | 1.457E-03 | 2.2E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.051 | printed | lens table of Embodiment 7 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.02 | mm | 0.006 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
