# Zoom lens, 11 elements, 6.41 to 30.4 mm

- lens: US7365911B2/embodiment-7
- source: US7365911B2
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.41 to 30.4
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens and image pickup apparatus". It
has 11 elements and 4 aspheric surfaces. The focal length is 6.41 to 30.4 mm. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d8 | d13 | d15 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.41 | not given | not given | 0.6 | 11.11 | 7.021 | 6.601 | 2.5 | 0.620471 |
| 2 | 14 | not given | not given | 5.771 | 5.94 | 3.873 | 7.359 | 4.891 | 0.613308 |
| 3 | 30.4 | not given | not given | 9.71 | 2 | 0.7 | 1.5 | 13.922 | 0.645098 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.843 | 0.6 | 1.84666 / 23.8 | element 1 |
| 2 | 16.202 | 2.18 | air |  |
| 3 | infinity | 12.22 | 1.84666 / 23.8 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 32.823 | 2.08 | 1.497 / 81.6 | element 2 |
| 6 | -23.648 | 0.2 | air |  |
| 7 | 16.68 | 1.52 | 1.65844 / 50.9 | element 3 |
| 8 | 158.882 | d8 | air |  |
| 9 | -66.087 | 0.5 | 1.804 / 46.6 | element 4 |
| 10 | 9.411 | 0.96 | air |  |
| 11 | -28.014 | 0.5 | 1.7725 / 49.6 | element 5 |
| 12 | 7.334 | 1.33 | 1.92286 / 20.9 | element 6 |
| 13 | 27.616 | d13 | air |  |
| 14 | 8.85 | 1.09 | 1.58913 / 61.2 | element 7, asphere |
| 15 | 20.861 | d15 | air |  |
| 16 | 6.335 | 1.29 | 1.497 / 81.6 | element 8 |
| 17 | 9.86 | 2.43 | 1.84666 / 23.8 | element 9 |
| 18 | 4.597 | 2.85 | 1.58913 / 61.2 | element 10 |
| 19 | 71.896 | d19 | air | asphere |
| 20 | 11.242 | 1.23 | 1.607 / 27 | element 11, asphere |
| 21 | 8.199 | d21 | air | asphere |
| 22 | infinity | 1.48 | 1.51633 / 64.1 |  |
| 23 | infinity | 0.4 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | -1.7365E-04 | -4.2916E-06 | 7.8475E-07 | -4.8037E-08 |
| 19 | 0 | 9.9658E-04 | 3.396E-05 | -6.7027E-07 | 1.3059E-07 |
| 20 | 0 | -3.032E-04 | -7.3575E-06 | 8.4197E-07 | -6.1989E-08 |
| 21 | 0 | -3.5409E-04 | 7.7622E-07 | 3.9783E-07 | -7.9665E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.41 | mm | 0.0256 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 30.4 | mm | 0.122 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
