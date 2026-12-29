# Zoom lens, 5 elements, 10 to 17 mm, f/4.4 to 7.4

- lens: US5270863A/embodiment-4
- source: US5270863A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 17
- f_number: 4.4 to 7.4
- half_field_deg: 23 to 14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 5 elements and
one aspheric surface. The focal length is 10 to 17 mm at f/4.4 to 7.4, with a half field of 23 to 14
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d10 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 4.4 | 23 | 8.474 | 1.41 | 9.267 | 1.157707 |
| 2 | not given | not given | not given | 5.097 | 3.573 | 10.481 | 1.156827 |
| 3 | 17 | 7.4 | 14 | 1.794 | 3.154 | 14.232 | 1.155373 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 202.6193 | 1 | 1.6968 / 55.52 | element 1 |
| 2 | 9.4339 | 8.1336 | air |  |
| 3 | infinity | d3 | air | stop |
| 4 | 25.2296 | 2.6 | 1.717 / 47.94 | element 2 |
| 5 | -16.0963 | 0.2 | air |  |
| 6 | 9.1424 | 4.5103 | 1.56732 / 42.83 | element 3 |
| 7 | -13.9626 | 2.3442 | 1.84666 / 23.88 | element 4 |
| 8 | 8.7361 | d8 | air |  |
| 9 | 57.3327 | 1.9 | 1.51633 / 64.15 | element 5 |
| 10 | -26.34 | d10 | air | asphere |
| 11 | infinity | 0.6 | 1.51633 |  |
| 12 | infinity | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 2.6966E-04 | 7.3706E-06 | 8.6099E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.5 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 17 | mm | 0.5 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the table does not mark it. The text says that it stands still together with the first lens
  group, and the table has a plane surface in air just behind that group.
