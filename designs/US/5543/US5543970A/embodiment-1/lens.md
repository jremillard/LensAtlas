# Zoom lens, 7 elements, 52.5 to 9.25 mm, f/2.32 to 1.63

- lens: US5543970A/embodiment-1
- source: US5543970A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 52.5 to 9.25
- f_number: 2.32 to 1.63
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 7 elements
and 3 aspheric surfaces. The focal length is 52.5 to 9.25 mm at f/2.32 to 1.63. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 52.5 | 2.32 | not given | 28.083 | 2.2 | 6 | 5 | 9.43748 |
| 2 | 19 | 1.63 | not given | 13.192 | 17.091 | 2.604 | 8.396 | 9.437429 |
| 3 | 9.25 | 1.63 | not given | 2 | 28.283 | 5.418 | 5.582 | 9.436683 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.516 | 1.5 | 1.84666 / 23.82 | element 1 |
| 2 | 19.677 | 1.3 | air |  |
| 3 | 21.111 | 5.1 | 1.713 / 53.93 | element 2 |
| 4 | -624.025 | d4 | air |  |
| 5 | -33.103 | 1.1 | 1.7725 / 49.77 | element 3 |
| 6 | 8.599 | 3 | air | asphere |
| 7 | 17.926 | 2.3 | 1.84666 / 23.82 | element 4 |
| 8 | 48.178 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 15.002 | 4.8 | 1.7725 / 49.77 | element 5, asphere |
| 11 | -98.832 | 4.4 | air |  |
| 12 | -23.994 | 1.5 | 1.84666 / 23.82 | element 6 |
| 13 | 22.588 | 1.7 | air |  |
| 14 | 25.915 | 4.2 | 1.691 / 54.75 | element 7, asphere |
| 15 | -16.278 | d15 | air |  |
| 16 | infinity | 5 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -2.1902E-04 | -6.3326E-07 | -3.4594E-08 |
| 10 | 0 | -1.7178E-05 | -8.2204E-08 | -8.7576E-11 |
| 14 | 0 | -1.1222E-04 | 8.1929E-08 | 9.8703E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.5 | mm | 0.21 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 9.25 | mm | 0.037 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
