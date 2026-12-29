# Zoom lens, 6 elements, 36.2 to 102 mm, f/3.5 to 6.2

- lens: US5424870A/embodiment-11
- source: US5424870A
- example: Embodiment 11, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 102
- f_number: 3.5 to 6.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 6
elements and 7 aspheric surfaces. The focal length is 36.2 to 102 mm at f/3.5 to 6.2. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 3.5 | not given | 4.5 | 14.382 | 6.413266 |
| 2 | 60.6 | 5 | not given | 14.486 | 7.288 | 21.358243 |
| 3 | 102 | 6.2 | not given | 29.763 | 1.2 | 37.973695 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.754 | 1.5 | 1.84666 / 23.82 | element 1 |
| 2 | 16.605 | 1.489 | air | asphere |
| 3 | 19.155 | 3.35 | 1.493 / 58.34 | element 2 |
| 4 | 57.022 | d4 | air | asphere |
| 5 | -15.101 | 1.532 | 1.77551 / 37.9 | element 3, asphere |
| 6 | -32.869 | 1.025 | air | asphere |
| 7 | -206.179 | 3.7 | 1.56883 / 56.04 | element 4 |
| 8 | -10.704 | d8 | air | asphere |
| 9 | -104.934 | 2.695 | 1.6815 / 36.64 | element 5, asphere |
| 10 | -68.743 | 3.85 | air |  |
| 11 | -13.563 | 1.799 | 1.72 / 54.71 | element 6, asphere |
| 12 | -129.937 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 2.3954E-06 | 1.2366E-08 | 3.5834E-11 |
| 4 | 0 | -4.8116E-06 | -5.9468E-09 | -1.3985E-10 |
| 5 | 0 | -3.1945E-04 | 1.2201E-06 | 3.2705E-09 |
| 6 | 0 | -2.0535E-04 | 1.6195E-06 | 1.2981E-08 |
| 8 | 0 | 6.0593E-05 | 4.1365E-07 | -4.7138E-09 |
| 9 | 0 | 3.4683E-05 | 3.68E-08 | 7.4374E-10 |
| 11 | 0 | 2.4938E-05 | -1.1414E-07 | -1.56E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 60.6 | mm | 0.242 | printed | lens table of Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Asphere: for surface 5 the text prints a second "A6"; it is read as A8.
