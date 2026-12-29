# Zoom lens, 8 elements, 52.5 to 9.24 mm, f/2.2 to 1.63

- lens: US5543970A/embodiment-23
- source: US5543970A
- example: Embodiment 23, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 52.5 to 9.24
- f_number: 2.2 to 1.63
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
and 2 aspheric surfaces. The focal length is 52.5 to 9.24 mm at f/2.2 to 1.63. The table gives 3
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
| 1 | 52.5 | 2.2 | not given | 24.748 | 1.5 | 5.5 | 6 | 12.794281 |
| 2 | 22 | 1.63 | not given | 13.155 | 16.093 | 1.842 | 9.658 | 12.792927 |
| 3 | 9.24 | 1.63 | not given | 1 | 31.248 | 4.946 | 6.554 | 12.793609 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.15 | 1.4 | 1.84666 / 23.82 | element 1 |
| 2 | 20.193 | 1.5 | air |  |
| 3 | 22.031 | 5 | 1.713 / 53.93 | element 2 |
| 4 | -362.85 | d4 | air |  |
| 5 | 38.905 | 1 | 1.7725 / 49.77 | element 3 |
| 6 | 13.723 | 2.4 | air |  |
| 7 | -23.792 | 1 | 1.713 / 53.93 | element 4 |
| 8 | 18.275 | 1.6 | air |  |
| 9 | 21.954 | 1.9 | 1.84666 / 23.82 | element 5 |
| 10 | 93.632 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 25.018 | 3.6 | 1.7725 / 49.77 | element 6, asphere |
| 13 | -35.322 | 4.6 | air |  |
| 14 | -20.882 | 1.6 | 1.80518 / 25.43 | element 7 |
| 15 | 18.857 | 1.4 | air |  |
| 16 | 32.428 | 6 | 1.7725 / 49.77 | element 8 |
| 17 | -13.703 | d17 | air | asphere |
| 18 | infinity | 4 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -4.7415E-05 | 5.1695E-08 | -2.1291E-09 |
| 17 | 0 | 2.2493E-05 | 1.1076E-07 | -1.9515E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.5 | mm | 0.21 | printed | lens table of Embodiment 23 in text.md |
| f_2 | focal length | position 2 | 22 | mm | 0.088 | printed | lens table of Embodiment 23 in text.md |
| f_3 | focal length | position 3 | 9.24 | mm | 0.037 | printed | lens table of Embodiment 23 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
