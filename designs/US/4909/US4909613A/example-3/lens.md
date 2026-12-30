# Zoom lens, 11 elements, 38 to 114 mm, f/3.55 to 10.66

- lens: US4909613A/example-3
- source: US4909613A
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38 to 114
- f_number: 3.55 to 10.66
- half_field_deg: 29 to 10.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens". It has 11 elements and 2 aspheric
surfaces. The focal length is 38 to 114 mm at f/3.55 to 10.66, with a half field of 29 to 10.7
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
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d13 | d20 |
|---|---|---|---|---|---|
| 1 | 38 | 3.55 | 29 | 10.985 | 2.427879 |
| 2 | 65.818 | not given | not given | 4.193 | 25.477979 |
| 3 | 114 | 10.66 | 10.7 | 0.271 | 65.398862 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.992 | 3.52 | 1.80518 / 25.5 | element 1 |
| 2 | 87.504 | 2.1 | air |  |
| 3 | -23.323 | 1.19 | 1.7725 / 49.6 | element 2 |
| 4 | -497.747 | 3.86 | air |  |
| 5 | 25.048 | 2.4 | 1.58913 / 61.3 | element 3 |
| 6 | -38.01 | 0.3 | air | asphere |
| 7 | -28.35 | 0.9 | 1.834 / 37.3 | element 4 |
| 8 | 30.563 | 0.3 | air |  |
| 9 | 49.772 | 2.4 | 1.58913 / 61.3 | element 5 |
| 10 | -22.947 | 0.2 | air |  |
| 11 | 46.953 | 0.9 | 1.8061 / 33.3 | element 6 |
| 12 | 19.24 | 2.4 | 1.6968 / 55.5 | element 7 |
| 13 | -37.052 | d13 | air | asphere |
| 14 | -120.953 | 3.4 | 1.5927 / 35.5 | element 8 |
| 15 | -24.496 | 2.4 | air |  |
| 16 | -29.363 | 1.1 | 1.7725 / 49.6 | element 9 |
| 17 | 86.534 | 6 | air |  |
| 18 | -15.34 | 1.5 | 1.8042 / 46.5 | element 10 |
| 19 | 146.645 | 4.8 | 1.84666 / 23.8 | element 11 |
| 20 | -43.91 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 4.1276E-06 | 3.0103E-08 | -4.32715E-10 |
| 13 | 0 | 3.05607E-06 | 1.30471E-07 | -1.6649E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38 | mm | 0.152 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 65.818 | mm | 0.263 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 114 | mm | 0.456 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
