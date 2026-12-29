# Zoom lens, 8 elements, 52.5 to 9.24 mm, f/2.28 to 1.63

- lens: US5543970A/embodiment-17
- source: US5543970A
- example: Embodiment 17, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 52.5 to 9.24
- f_number: 2.28 to 1.63
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
and 2 aspheric surfaces. The focal length is 52.5 to 9.24 mm at f/2.28 to 1.63. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d11 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 52.5 | 2.28 | not given | 26.906 | 1.5 | 6 | 6 | 13.785308 |
| 2 | 20 | 1.63 | not given | 13.039 | 15.367 | 2.407 | 9.593 | 13.787089 |
| 3 | 9.24 | 1.63 | not given | 1 | 27.406 | 5.353 | 6.647 | 13.786958 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.437 | 1.4 | 1.84666 / 23.82 | element 1 |
| 2 | 20.972 | 1.5 | air |  |
| 3 | 22.864 | 4.9 | 1.713 / 53.93 | element 2 |
| 4 | -359.037 | d4 | air |  |
| 5 | 49.216 | 1 | 1.7725 / 49.77 | element 3 |
| 6 | 13.73 | 2.3 | air |  |
| 7 | -21.802 | 1 | 1.713 / 53.93 | element 4 |
| 8 | 19.719 | 1.6 | air |  |
| 9 | 23.785 | 2.1 | 1.84666 / 23.82 | element 5 |
| 10 | 190.429 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 29.251 | 3.5 | 1.7725 / 49.77 | element 6, asphere |
| 13 | -32.011 | 4.6 | air |  |
| 14 | -21.532 | 1.6 | 1.80518 / 25.43 | element 7 |
| 15 | 19.646 | 1.4 | air |  |
| 16 | 33.168 | 6 | 1.7725 / 49.77 | element 8 |
| 17 | -13.621 | d17 | air | asphere |
| 18 | infinity | 4 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -5.3927E-05 | 3.5786E-08 | -2.3485E-09 |
| 17 | 0 | 2.1957E-05 | 7.4721E-08 | -1.2133E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.5 | mm | 0.21 | printed | lens table of Embodiment 17 in text.md |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | lens table of Embodiment 17 in text.md |
| f_3 | focal length | position 3 | 9.24 | mm | 0.037 | printed | lens table of Embodiment 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
