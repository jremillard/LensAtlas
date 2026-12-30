# Zoom lens, 5 elements, 41.2 to 58.2 mm, f/4.6 to 6.6

- lens: US4772106A/embodiment-5
- source: US4772106A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 41.2 to 58.2
- f_number: 4.6 to 6.6
- half_field_deg: 0.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 5
elements and one aspheric surface. The focal length is 41.2 to 58.2 mm at f/4.6 to 6.6, with a half
field of 0.8 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 41.2 | 4.6 | 0.8 | 11.207 | 13.004116 |
| 2 | 58.2 | 6.6 | not given | 0.839 | 35.882976 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.546 | 4.85 | 1.70154 / 41.24 | element 1 |
| 2 | 66.673 | 1.66 | air |  |
| 3 | -54.063 | 1.36 | 1.80518 / 25.43 | element 2 |
| 4 | 14.903 | 3.96 | air | asphere |
| 5 | 26.3 | 6.11 | 1.59551 / 39.21 | element 3 |
| 6 | -17.395 | 1.5 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -385.202 | 2 | 1.51742 / 52.41 | element 4 |
| 9 | -24.449 | 2.89 | air |  |
| 10 | -18.103 | 1 | 1.79952 / 42.24 | element 5 |
| 11 | 1094.867 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 2.6854E-05 | 4.5187E-07 | 9.2832E-09 | -1.4695E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.2 | mm | 0.165 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 58.2 | mm | 0.233 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
