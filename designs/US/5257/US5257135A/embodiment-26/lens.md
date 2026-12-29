# Zoom lens, 9 elements, 28.8 to 82.5 mm, f/4.1 to 5.8

- lens: US5257135A/embodiment-26
- source: US5257135A
- example: Embodiment 26, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 82.5
- f_number: 4.1 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 9
elements and 9 aspheric surfaces. The focal length is 28.8 to 82.5 mm at f/4.1 to 5.8. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.1 | not given | 1 | 11.811 | 7 | 41.418934 |
| 2 | 50 | 5.2 | not given | 6.099 | 6.506 | 3 | 51.721914 |
| 3 | 82.5 | 5.8 | not given | 12.333 | 1.5 | 1 | 57.727443 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.567 | 1.2 | 1.84666 / 23.82 | element 1 |
| 2 | 42 | 5 | 1.67 / 57.07 | element 2 |
| 3 | 125.805 | 0.1 | air |  |
| 4 | 26.527 | 5 | 1.6968 / 56.47 | element 3 |
| 5 | 77.715 | d5 | air | asphere |
| 6 | 45 | 1.7 | 1.7725 / 49.77 | element 4, asphere |
| 7 | 10.494 | 6 | air |  |
| 8 | 1028.362 | 2.5 | 1.72 / 54.71 | element 5, asphere |
| 9 | 22.712 | 1.5 | air | asphere |
| 10 | 32.159 | 2.5 | 1.84666 / 23.82 | element 6, asphere |
| 11 | 163.091 | d11 | air | asphere |
| 12 | infinity | d12 | air | stop |
| 13 | 16.164 | 8 | 1.5168 / 64.2 | element 7, asphere |
| 14 | -13 | 2 | 1.65446 / 33.86 | element 8 |
| 15 | -22.981 | 1.336 | air | asphere |
| 16 | 41.898 | 3.83 | 1.84666 / 23.83 | element 9, asphere |
| 17 | 23.841 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 8.7409E-07 | -1.3311E-09 | 1.9402E-12 |
| 6 | 0 | -6.2856E-06 | 2.9925E-08 | 7.4042E-10 |
| 8 | 0 | -2.7796E-05 | 2.9925E-08 | 7.4042E-10 |
| 9 | 0 | -2.4344E-05 | 3.1219E-08 | 2.8284E-09 |
| 10 | 0 | -1.7966E-05 | 3.1608E-08 | -1.4104E-09 |
| 11 | 0 | -5.0795E-05 | -7.0049E-08 | -2.2029E-09 |
| 13 | 0 | -1.4991E-05 | -1.5254E-07 | -2.342E-10 |
| 15 | 0 | -3.1119E-05 | 2.9796E-08 | 5.6235E-10 |
| 16 | 0 | -6.3314E-05 | -1.9189E-07 | 1.7923E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 26 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 26 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | lens table of Embodiment 26 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
