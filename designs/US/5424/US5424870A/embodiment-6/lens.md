# Zoom lens, 4 elements, 39.3 to 67.9 mm, f/4.1 to 6.6

- lens: US5424870A/embodiment-6
- source: US5424870A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 67.9
- f_number: 4.1 to 6.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 4
elements and 4 aspheric surfaces. The focal length is 39.3 to 67.9 mm at f/4.1 to 6.6. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d8 |
|---|---|---|---|---|---|---|
| 1 | 39.3 | 4.1 | not given | 4.036 | 17 | 11.058906 |
| 2 | 51.7 | 5.3 | not given | 5.736 | 12.18 | 22.894664 |
| 3 | 67.9 | 6.6 | not given | 8.536 | 8.434 | 37.34902 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.265 | 2.402 | 1.62041 / 60.29 | element 1 |
| 2 | 16.236 | d2 | air |  |
| 3 | -30.372 | 5.253 | 1.8335 / 21 | element 2, asphere |
| 4 | -64.733 | 5.977 | air |  |
| 5 | 41.812 | 2.711 | 1.5168 / 64.2 | element 3 |
| 6 | -18.546 | d6 | air | asphere |
| 7 | -27.129 | 1.5 | 1.729 / 53.48 | element 4, asphere |
| 8 | 98.183 | d8 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 4.8841 | -1.4984E-05 | 1.8372E-07 | -1.6149E-08 | 6.9497E-11 | 7.0871E-12 |
| 6 | -1.59057 | 4.6413E-06 | -2.9499E-07 | 5.1868E-09 | -1.8063E-11 | -4.9386E-13 |
| 7 | -0.57144 | 2.2297E-06 | 5.3694E-09 | 9.6064E-09 | -1.3988E-10 | 5.3816E-13 |
| 8 | -14.569 | -1.7159E-05 | 4.1785E-07 | -1.0944E-09 | -1.4183E-11 | 6.5682E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 51.7 | mm | 0.207 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
