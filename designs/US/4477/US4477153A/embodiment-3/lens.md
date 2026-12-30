# Zoom lens, 11 elements, 20.5 to 34.48 mm

- lens: US4477153A/embodiment-3
- source: US4477153A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.5 to 34.48
- f_number: not given
- half_field_deg: 46.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Ultrawide angle zoom objective". It has 11
elements and one aspheric surface. The focal length is 20.5 to 34.48 mm, with a half field of 46.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d22 |
|---|---|---|---|---|---|
| 1 | 20.5 | not given | 46.5 | 22.92 | 36.425813 |
| 2 | 26.65 | not given | not given | 10.32 | 42.988441 |
| 3 | 34.48 | not given | not given | 0.78 | 51.34757 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.3 | 2.1 | 1.6968 / 55.5 | element 1, asphere |
| 2 | 19.79 | 9.04 | air |  |
| 3 | 217.5 | 3.49 | 1.60311 / 60.7 | element 2 |
| 4 | -93.53 | 2.17 | air |  |
| 5 | -70.55 | 2.89 | 1.7859 / 44.2 | element 3 |
| 6 | 31.34 | 5.15 | air |  |
| 7 | 40.34 | 3.62 | 1.80518 / 25.4 | element 4 |
| 8 | 400.48 | d8 | air |  |
| 9 | 45.58 | 5.85 | 1.7725 / 49.6 | element 5 |
| 10 | -263 | 2 | air |  |
| 11 | 53.88 | 5.85 | 1.8061 / 40.9 | element 6 |
| 12 | -55.05 | 2.14 | air |  |
| 13 | -27.41 | 3.61 | 1.84666 / 23.9 | element 7 |
| 14 | 246.01 | 1.32 | air |  |
| 15 | -1209.01 | 3.65 | 1.60311 / 60.7 | element 8 |
| 16 | -49.48 | 1.42 | air |  |
| 17 | 436.16 | 1.7 | 1.834 / 37.2 | element 9 |
| 18 | 31.96 | 1.63 | air |  |
| 19 | -146.93 | 2.44 | 1.48749 / 70.1 | element 10 |
| 20 | -24.71 | 0.1 | air |  |
| 21 | 305.07 | 2.69 | 1.48749 / 70.1 | element 11 |
| 22 | -39.35 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.42E-06 | -2.27E-09 | 4.11E-12 | -4.47E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.5 | mm | 0.082 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 26.65 | mm | 0.107 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 34.48 | mm | 0.138 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text names an angular field of up to 93 degrees at the wide end for the invention as a
  whole, not next to the table.
