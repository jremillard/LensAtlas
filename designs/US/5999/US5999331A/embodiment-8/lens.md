# Zoom lens, 4 elements, 23.2 to 43.8 mm, f/5.74 to 6.8

- lens: US5999331A/embodiment-8
- source: US5999331A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 23.2 to 43.8
- f_number: 5.74 to 6.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 4 elements and 4
aspheric surfaces. The focal length is 23.2 to 43.8 mm at f/5.74 to 6.8. The table gives 3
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
| 1 | 23.2 | 5.74 | not given | 9.136 | 5.438256 |
| 2 | 34 | 6.2 | not given | 4.562 | 16.833556 |
| 3 | 43.8 | 6.8 | not given | 2.364 | 27.17207 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.97 | 1.7 | 1.84506 / 23.66 | element 1, asphere |
| 2 | -20.32 | 3.577 | air | asphere |
| 3 | 70.758 | 3.283 | 1.48749 / 70.44 | element 2 |
| 4 | -8.812 | 1 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -26.729 | 2.5 | 1.62017 / 24.01 | element 3, asphere |
| 7 | -17.038 | 3.584 | air | asphere |
| 8 | -8.69 | 0.8 | 1.6942 / 39.56 | element 4 |
| 9 | -65.045 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.0614E-04 | 8.0984E-06 | 5.1777E-08 | -2.0828E-09 | -3.3776E-11 | -4.2312E-12 |
| 2 | 0 | 3.1615E-04 | 8.0354E-06 | 4.35E-07 | -1.8699E-08 | 3.7975E-10 | -4.2312E-12 |
| 6 | 0 | 7.1571E-05 | -4.1851E-07 | 4.0008E-07 | -2.5565E-08 | 5.705E-10 | -4.2312E-12 |
| 7 | 0 | -5.0606E-06 | 7.4298E-07 | 1.585E-07 | -8.4091E-09 | 1.1539E-10 | -3.4681E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.2 | mm | 0.0928 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 34 | mm | 0.136 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 43.8 | mm | 0.175 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
