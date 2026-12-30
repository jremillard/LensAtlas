# Zoom lens, 8 elements, 8.14 to 22.93 mm

- lens: US7215484B2/embodiment-2
- source: US7215484B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.14 to 22.93
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens". It has 8 elements and 4
aspheric surfaces. The focal length is 8.14 to 22.93 mm. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 8.14 | not given | not given | 15.567 | 6.933 | 4.578 | 0.63371 |
| 2 | 13.64 | not given | not given | 6.804 | 13.199 | 3.935 | 0.603473 |
| 3 | 22.93 | not given | not given | 1.911 | 23.052 | 2.1 | 0.58663 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.722 | 0.95 | 1.816 / 46.6 | element 1 |
| 2 | 7.915 | 0.05 | 1.51313 / 53.9 | element 2 |
| 3 | 6.92 | 2.33 | air | asphere |
| 4 | 11.631 | 1.73 | 1.84666 / 23.8 | element 3 |
| 5 | 27.306 | d5 | air |  |
| 6 | 8.232 | 1.71 | 1.76802 / 49.2 | element 4, asphere |
| 7 | -47.856 | 0.45 | 1.60342 / 38 | element 5 |
| 8 | 4.928 | 2.14 | 1.72916 / 54.7 | element 6 |
| 9 | -58.967 | 0.2 | air |  |
| 10 | 9.918 | 0.55 | 1.71736 / 29.5 | element 7 |
| 11 | 4.389 | d11 | air |  |
| 12 | 30.106 | 1.9 | 1.6935 / 53.2 | element 8, asphere |
| 13 | -33.255 | d13 | air | asphere |
| 14 | infinity | 0.43 | 1.5488 / 67 |  |
| 15 | infinity | 0.39 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | -3.3744E-04 | -2.0616E-06 | -7.8255E-08 | -4.1031E-09 | 1.0916E-10 | -1.3842E-12 |
| 6 | 0 | -3.2997E-04 | 1.7339E-06 | -6.3546E-07 | 2.7596E-08 | -3.681E-10 | -1.9222E-11 |
| 12 | 0 | -5.481E-05 | 8.1102E-06 | -5.5235E-07 | -1.8134E-08 | 1.1391E-09 | -1.9222E-11 |
| 13 | 0 | -2.1439E-05 | 9.0505E-06 | -1.0394E-06 | 1.8183E-08 | -1.2164E-10 | -9.5739E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.14 | mm | 0.0326 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 13.64 | mm | 0.0546 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 22.93 | mm | 0.0917 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
