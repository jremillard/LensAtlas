# Zoom lens, 8 elements, 36 to 101.8 mm, f/4.1 to 7.9

- lens: US5424870A/embodiment-13
- source: US5424870A
- example: Embodiment 13, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 101.8
- f_number: 4.1 to 7.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 8
elements and 5 aspheric surfaces. The focal length is 36 to 101.8 mm at f/4.1 to 7.9. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 36 | 4.1 | not given | 2.5 | 13.959 | 7.052192 |
| 2 | 60.6 | 5.9 | not given | 9.459 | 7.398 | 22.30677 |
| 3 | 101.8 | 7.9 | not given | 18.05 | 2.2 | 42.962391 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.87 | 1.4 | 1.84666 / 23.82 | element 1 |
| 2 | 34.737 | 0.6 | air | asphere |
| 3 | 19.028 | 4.8 | 1.4931 / 83.58 | element 2 |
| 4 | 91.606 | d4 | air |  |
| 5 | 103.63 | 1.55 | 1.72 / 54.71 | element 3, asphere |
| 6 | 9.129 | 0.5 | air | asphere |
| 7 | 9.393 | 1.85 | 1.67339 / 29.25 | element 4 |
| 8 | 14.341 | 2.65 | air |  |
| 9 | 23.905 | 1.4 | 1.8335 / 21 | element 5 |
| 10 | 16.949 | 4.8 | 1.51728 / 69.43 | element 6 |
| 11 | -10.563 | d11 | air |  |
| 12 | -44.349 | 3.8 | 1.84666 / 23.82 | element 7, asphere |
| 13 | -29.212 | 3.45 | air |  |
| 14 | -11.195 | 1.4 | 1.6968 / 56.47 | element 8, asphere |
| 15 | -174.89 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 2.2665E-06 | 2.5102E-08 | -2.6805E-10 | 1.6445E-12 | -3.5303E-15 |
| 5 | 0 | -8.7677E-06 | -1.3098E-07 | -1.61E-08 | 3.2927E-10 | 2.1321E-12 |
| 6 | 0 | 1.5423E-04 | 1.0231E-06 | 4.1976E-08 | 1.386E-10 | 3.7871E-13 |
| 12 | 0 | 2.833E-05 | -1.1118E-07 | 5.5252E-09 | -1.07774E-10 | 6.3446E-13 |
| 14 | 0 | 5.6916E-05 | -3.747E-07 | 6.7325E-09 | -3.1371E-11 | 4.2714E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 13 in text.md |
| f_2 | focal length | position 2 | 60.6 | mm | 0.242 | printed | lens table of Embodiment 13 in text.md |
| f_3 | focal length | position 3 | 101.8 | mm | 0.407 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
