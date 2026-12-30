# Zoom lens, 11 elements, 20.5 to 34.5 mm

- lens: US4477153A/embodiment-4
- source: US4477153A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.5 to 34.5
- f_number: not given
- half_field_deg: 46.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Ultrawide angle zoom objective". It has 11
elements and one aspheric surface. The focal length is 20.5 to 34.5 mm, with a half field of 46.5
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
| 1 | 20.5 | not given | 46.5 | 22.22 | 36.530466 |
| 2 | 26.5 | not given | not given | 10.38 | 43.14858 |
| 3 | 34.5 | not given | not given | 1.12 | 51.861385 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.22 | 2.1 | 1.6968 / 55.5 | element 1, asphere |
| 2 | 19.81 | 9.03 | air |  |
| 3 | 364.2 | 3.49 | 1.60311 / 60.7 | element 2 |
| 4 | -102.73 | 2.42 | air |  |
| 5 | -78.86 | 2.42 | 1.7725 / 49.6 | element 3 |
| 6 | 28.18 | 4.99 | air |  |
| 7 | 37.11 | 3.62 | 1.74 / 28.3 | element 4 |
| 8 | 645.86 | d8 | air |  |
| 9 | 49.21 | 5.85 | 1.7725 / 49.6 | element 5 |
| 10 | -194.7 | 2 | air |  |
| 11 | 48.3 | 5.85 | 1.8061 / 40.9 | element 6 |
| 12 | -50.01 | 1.73 | air |  |
| 13 | -28.55 | 3.56 | 1.84666 / 23.9 | element 7 |
| 14 | 174.26 | 1.32 | air |  |
| 15 | 1143.68 | 3.65 | 1.51633 / 64.1 | element 8 |
| 16 | -56.74 | 1.42 | air |  |
| 17 | 388.24 | 1.7 | 1.834 / 37.2 | element 9 |
| 18 | 31.03 | 1.85 | air |  |
| 19 | -108.43 | 2.44 | 1.48749 / 70.1 | element 10 |
| 20 | -23.81 | 0.1 | air |  |
| 21 | 270.05 | 2.59 | 1.48749 / 70.1 | element 11 |
| 22 | -38.65 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.19E-06 | -1.23E-09 | 1.87E-12 | 1.66E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.5 | mm | 0.082 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 26.5 | mm | 0.106 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 34.5 | mm | 0.138 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text names an angular field of up to 93 degrees at the wide end for the invention as a
  whole, not next to the table.
