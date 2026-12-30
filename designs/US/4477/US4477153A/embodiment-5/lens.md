# Zoom lens, 11 elements, 20.53 to 34.54 mm

- lens: US4477153A/embodiment-5
- source: US4477153A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.53 to 34.54
- f_number: not given
- half_field_deg: 46.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Ultrawide angle zoom objective". It has 11
elements and one aspheric surface. The focal length is 20.53 to 34.54 mm, with a half field of 46.5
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
| 1 | 20.53 | not given | 46.5 | 22.23 | 36.472205 |
| 2 | 26.49 | not given | not given | 10.64 | 42.990404 |
| 3 | 34.54 | not given | not given | 1.31 | 51.820294 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.82 | 2.1 | 1.6968 / 55.5 | element 1, asphere |
| 2 | 19.91 | 8.61 | air |  |
| 3 | 221.15 | 3.49 | 1.60311 / 60.7 | element 2 |
| 4 | -116.52 | 2.74 | air |  |
| 5 | -78.55 | 2.74 | 1.7725 / 49.6 | element 3 |
| 6 | 27.78 | 4.99 | air |  |
| 7 | 36.86 | 3.62 | 1.74 / 28.3 | element 4 |
| 8 | 560.95 | d8 | air |  |
| 9 | 52.81 | 5.85 | 1.7725 / 49.6 | element 5 |
| 10 | -180.26 | 2 | air |  |
| 11 | 45.53 | 5.85 | 1.8061 / 40.9 | element 6 |
| 12 | -49.23 | 1.76 | air |  |
| 13 | -28.49 | 3.56 | 1.84666 / 23.9 | element 7 |
| 14 | 178.87 | 1.32 | air |  |
| 15 | -844.9 | 3.65 | 1.51633 / 64.1 | element 8 |
| 16 | -49.24 | 1.42 | air |  |
| 17 | 592.57 | 1.7 | 1.834 / 37.2 | element 9 |
| 18 | 31.12 | 1.85 | air |  |
| 19 | -101.35 | 2.44 | 1.48749 / 70.1 | element 10 |
| 20 | -23.65 | 0.1 | air |  |
| 21 | 251.04 | 2.59 | 1.48749 / 70.1 | element 11 |
| 22 | -39.7 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.19E-06 | -1.23E-09 | 1.87E-12 | 1.66E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.53 | mm | 0.0821 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 26.49 | mm | 0.106 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 34.54 | mm | 0.138 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text names an angular field of up to 93 degrees at the wide end for the invention as a
  whole, not next to the table.
- The aspheric terms are printed with the same values as those of Embodiment 4.
