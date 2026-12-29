# Zoom lens, 8 elements, 39.3 mm, f/4.2

- lens: US6657792B2/embodiment-1-lens-table-3
- source: US6657792B2
- example: Embodiment 1 lens table 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39.3
- f_number: 4.2
- half_field_deg: 28.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 39.3 mm at f/4.2, with a half field of 28.2 degrees.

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
- Half field: 28.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.785 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | -46.643 | 0.1 | air |  |
| 3 | 52.378 | 2.9 | 1.6968 / 55.5 | element 2 |
| 4 | -52.378 | 2.49 | air |  |
| 5 | -24.922 | 1.5 | 1.7859 / 44.2 | element 3 |
| 6 | 14.011 | 3.31 | 1.80518 / 25.4 | element 4 |
| 7 | 57.831 | 3.1 | air |  |
| 8 | 14.286 | 1.5 | 1.84666 / 23.8 | element 5 |
| 9 | 10 | 4.19 | 1.58636 / 60.9 | element 6 |
| 10 | -22.418 | 15.06 | air | asphere |
| 11 | 636.626 | 2.9 | 1.58547 / 29.9 | element 7, asphere |
| 12 | -36.701 | 3.96 | air |  |
| 13 | -10.417 | 1.5 | 1.72916 / 54.7 | element 8 |
| 14 | -165.355 | 10.318847 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 7.8571E-05 | -1.3367E-07 | 0 |
| 11 | 0 | 8.1437E-05 | -2.4992E-07 | 6.9077E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39.3 | mm | 0.157 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 10.33 | mm | 0.0413 | printed | lens table of Embodiment 1 lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
