# Zoom lens, 11 elements, 38 to 114 mm, f/3.55 to 10.6

- lens: US4909613A/example-7
- source: US4909613A
- example: Example 7, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38 to 114
- f_number: 3.55 to 10.6
- half_field_deg: 28.9 to 10.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens". It has 11 elements and 2 aspheric
surfaces. The focal length is 38 to 114 mm at f/3.55 to 10.6, with a half field of 28.9 to 10.7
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
| 1 | 38 | 3.55 | 28.9 | 11.004 | 2.412145 |
| 2 | 65.818 | not given | not given | 4.212 | 25.500583 |
| 3 | 114 | 10.6 | 10.7 | 0.29 | 65.541464 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.015 | 3.52 | 1.80518 / 25.5 | element 1 |
| 2 | 87.346 | 2.1 | air |  |
| 3 | -23.343 | 1.24 | 1.7725 / 49.6 | element 2 |
| 4 | -496.963 | 3.838 | air |  |
| 5 | 25.041 | 2.4 | 1.58913 / 61.3 | element 3 |
| 6 | -37.941 | 0.3 | air | asphere |
| 7 | -28.361 | 0.9 | 1.834 / 37.3 | element 4 |
| 8 | 30.569 | 0.3 | air |  |
| 9 | 49.729 | 2.4 | 1.58913 / 61.3 | element 5 |
| 10 | -22.931 | 0.2 | air |  |
| 11 | 46.974 | 0.9 | 1.8061 / 33.3 | element 6 |
| 12 | 19.133 | 2.4 | 1.6968 / 55.5 | element 7 |
| 13 | -37.12 | d13 | air | asphere |
| 14 | -121.322 | 3.4 | 1.5927 / 35.5 | element 8 |
| 15 | -24.488 | 2.4 | air |  |
| 16 | -29.39 | 1.1 | 1.7725 / 49.6 | element 9 |
| 17 | 84.305 | 6 | air |  |
| 18 | -15.366 | 1.5 | 1.8042 / 46.5 | element 10 |
| 19 | 162.163 | 4.8 | 1.84666 / 23.8 | element 11 |
| 20 | -43.675 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 4.11843E-06 | 2.99534E-08 | -4.31082E-10 |
| 13 | 0 | 3.04853E-06 | 1.30204E-07 | -1.66599E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38 | mm | 0.152 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 65.818 | mm | 0.263 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 114 | mm | 0.456 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint: the patent prints the term A6 of surface 13 with a minus sign, -1.30204E-07. Example 3,
  almost the same lens, has +1.30471E-07. With the plus sign the rays at the edge of the pupil meet
  at the focus within 0.02 mm, with the minus sign they miss it by 0.2 mm to 0.6 mm.
