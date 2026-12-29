# Zoom lens, 6 elements, 7.5 to 18 mm, f/2.7 to 4.7

- lens: US6597513B2/embodiment-5
- source: US6597513B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.5 to 18
- f_number: 2.7 to 4.7
- half_field_deg: 33.3 to 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 6 elements and 5
aspheric surfaces. The focal length is 7.5 to 18 mm at f/2.7 to 4.7, with a half field of 33.3 to
14.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 7.5 | 2.7 | 33.3 | 14.52 | 3.58 | 4.21 | 0.003518 |
| 2 | 13.5 | 3.9 | 19.5 | 5.39 | 11.04 | 3.49 | -0.001772 |
| 3 | 18 | 4.7 | 14.7 | 2.5 | 16.09 | 3 | -0.003674 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 432.332 | 1.2 | 1.8061 / 40.9 | element 1, asphere |
| 2 | 7.149 | 2.41 | air |  |
| 3 | 11.659 | 1.96 | 1.84666 / 23.8 | element 2 |
| 4 | 33.548 | d4 | air |  |
| 5 | infinity | 1 | air | stop in the patent, stop |
| 6 | 7.332 | 2.34 | 1.6935 / 53.2 | 5 in the patent, element 3, asphere |
| 7 | -20.821 | 0.1 | air | 6 in the patent, asphere |
| 8 | 13.764 | 2 | 1.841 / 43.2 | 7 in the patent, element 4 |
| 9 | 46.416 | 1 | 1.84666 / 23.8 | 8 in the patent, element 5 |
| 10 | 4.758 | d10 | air | 9 in the patent |
| 11 | 15.03 | 2.98 | 1.58913 / 61.2 | 10 in the patent, element 6, asphere |
| 12 | -55.816 | d12 | air | 11 in the patent, asphere |
| 13 | infinity | 2.7 | 1.51633 / 64.1 | 12 in the patent |
| 14 | infinity | d14 | air | 13 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.5034E-04 | -9.9495E-08 | 0 |
| 6 | 0 | -3.2552E-04 | 0 | -1.3943E-07 |
| 7 | 0 | 2.1404E-04 | 0 | 0 |
| 11 | 0 | 2.6028E-05 | 0 | 0 |
| 12 | 0 | 4.0799E-05 | -8.9583E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.5 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 13.5 | mm | 0.054 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 18 | mm | 0.072 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
