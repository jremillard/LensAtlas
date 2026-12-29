# Zoom lens, 8 elements, 52.5 to 9.25 mm, f/2.26 to 1.63

- lens: US5543970A/embodiment-13
- source: US5543970A
- example: Embodiment 13, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 52.5 to 9.25
- f_number: 2.26 to 1.63
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
and 2 aspheric surfaces. The focal length is 52.5 to 9.25 mm at f/2.26 to 1.63. The table gives 3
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

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 52.5 | 2.26 | not given | 27.781 | 2.9 | 6.1 | 5 | 11.877187 |
| 2 | 19 | 1.63 | not given | 13.608 | 17.073 | 2.55 | 8.55 | 11.87433 |
| 3 | 9.25 | 1.63 | not given | 2 | 28.681 | 5.106 | 5.994 | 11.873353 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.956 | 1.5 | 1.84666 / 23.82 | element 1 |
| 2 | 20.655 | 1.4 | air |  |
| 3 | 22.367 | 5.1 | 1.713 / 53.93 | element 2 |
| 4 | -518.546 | d4 | air |  |
| 5 | -48.256 | 1.1 | 1.7725 / 49.77 | element 3 |
| 6 | 8.438 | 2.1 | air | asphere |
| 7 | 12.788 | 3 | 1.84666 / 23.82 | element 4 |
| 8 | 22.14 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 17.606 | 3.6 | 1.7725 / 49.77 | element 5 |
| 11 | -908.042 | 6.2 | air |  |
| 12 | -16.748 | 3.2 | 1.80518 / 25.43 | element 6 |
| 13 | 24.715 | 1.1 | air |  |
| 14 | 147.895 | 2.7 | 1.691 / 54.75 | element 7 |
| 15 | -35.094 | 0.1 | air |  |
| 16 | 23.471 | 4 | 1.713 / 53.93 | element 8, asphere |
| 17 | -21.402 | d17 | air |  |
| 18 | infinity | 5 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -1.4744E-04 | -3.3281E-07 | -3.9797E-08 |
| 16 | 0 | -5.077E-05 | 8.2764E-08 | -2.6199E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.5 | mm | 0.21 | printed | lens table of Embodiment 13 in text.md |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | lens table of Embodiment 13 in text.md |
| f_3 | focal length | position 3 | 9.25 | mm | 0.037 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
