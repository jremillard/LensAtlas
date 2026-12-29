# Zoom lens, 6 elements, 52.5 to 9.25 mm, f/2 to 1.85

- lens: US5543970A/embodiment-25
- source: US5543970A
- example: Embodiment 25, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 52.5 to 9.25
- f_number: 2 to 1.85
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 6 elements
and 3 aspheric surfaces. The focal length is 52.5 to 9.25 mm at f/2 to 1.85. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d12 | d14 |
|---|---|---|---|---|---|---|---|---|
| 1 | 52.5 | 2 | not given | 33.365 | 1 | 11.5 | 5 | 19.343527 |
| 2 | 19 | 1.99 | not given | 15.976 | 18.389 | 9.268 | 7.232 | 19.344882 |
| 3 | 9.25 | 1.85 | not given | 1.2 | 33.165 | 11.473 | 5.027 | 19.345024 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.279 | 1.5 | 1.84666 / 23.82 | element 1 |
| 2 | 21.375 | 1.4 | air |  |
| 3 | 22.873 | 5.2 | 1.713 / 53.93 | element 2 |
| 4 | 149.991 | d4 | air |  |
| 5 | 319.484 | 1.2 | 1.7725 / 49.77 | element 3 |
| 6 | 8.318 | 5.1 | air |  |
| 7 | 182.368 | 2 | 1.84666 / 23.82 | element 4 |
| 8 | -58.238 | d8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 30.8 | 7.5 | 1.618 / 63.39 | element 5, asphere |
| 11 | -10.681 | 1.5 | 1.84666 / 23.82 | element 6 |
| 12 | -16.904 | d12 | air | asphere |
| 13 | infinity | 5 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -7.8998E-05 | -4.8403E-07 | -7.143E-09 |
| 10 | 0 | -5.7308E-05 | 1.9747E-07 | -6.5991E-09 |
| 12 | 0 | -1.0183E-05 | 2.2653E-08 | -2.0323E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.5 | mm | 0.21 | printed | lens table of Embodiment 25 in text.md |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | lens table of Embodiment 25 in text.md |
| f_3 | focal length | position 3 | 9.25 | mm | 0.037 | printed | lens table of Embodiment 25 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
