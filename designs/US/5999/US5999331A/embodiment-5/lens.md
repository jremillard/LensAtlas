# Zoom lens, 4 elements, 24.6 to 68.2 mm, f/5.74 to 10.17

- lens: US5999331A/embodiment-5
- source: US5999331A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.6 to 68.2
- f_number: 5.74 to 10.17
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 4 elements and 4
aspheric surfaces. The focal length is 24.6 to 68.2 mm at f/5.74 to 10.17. The table gives 3
positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 |
|---|---|---|---|---|---|
| 1 | 24.6 | 5.74 | not given | 11.505 | 4.89867 |
| 2 | 40 | 7.16 | not given | 5.757 | 19.367885 |
| 3 | 68.2 | 10.17 | not given | 1.96 | 45.863402 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.304 | 2 | 1.84506 / 23.66 | element 1, asphere |
| 2 | -29.139 | 4.369 | air | asphere |
| 3 | 53.726 | 2.9 | 1.48749 / 70.44 | element 2 |
| 4 | -10.053 | 1 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -79.446 | 2.9 | 1.5251 / 56.38 | element 3, asphere |
| 7 | -19.848 | 3 | air | asphere |
| 8 | -8.81 | 0.8 | 1.7725 / 49.62 | element 4 |
| 9 | -79.956 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.2877E-05 | 9.9746E-06 | -3.7907E-07 | 1.0436E-08 | -1.195E-10 | -2.7461E-12 |
| 2 | 0 | 1.5894E-04 | 6.1193E-06 | 1.2874E-07 | -1.0626E-08 | 2.6255E-10 | -2.7461E-12 |
| 6 | 0 | 1.3642E-04 | -6.7926E-06 | 7.2347E-07 | -2.8886E-08 | 4.8278E-10 | -2.7461E-12 |
| 7 | 0 | -2.3682E-05 | 2.5515E-06 | -9.9089E-08 | 4.4368E-09 | -1.4849E-10 | 1.5762E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.6 | mm | 0.0984 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 68.2 | mm | 0.273 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
