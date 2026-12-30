# Zoom lens, 6 elements, 3.3 to 9.4 mm, f/1.98 to 2.9

- lens: US6025961A/embodiment-4
- source: US6025961A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.3 to 9.4
- f_number: 1.98 to 2.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system having two lens units". It has 6
elements and 4 aspheric surfaces. The focal length is 3.3 to 9.4 mm at f/1.98 to 2.9. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 3.3 | 1.98 | not given | 15.308 | 0.8 | 2.000459 |
| 2 | 5.5 | 2.32 | not given | 5.977 | 2.621 | 1.999839 |
| 3 | 9.4 | 2.9 | not given | 0.45 | 5.698 | 1.999351 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.328 | 0.5 | 1.6228 / 56.88 | element 1 |
| 2 | 4.691 | 1.314 | air |  |
| 3 | 9.715 | 0.4 | 1.7545 / 51.57 | element 2 |
| 4 | 4.322 | 1.311 | air |  |
| 5 | 13.436 | 2.224 | 1.84666 / 23.82 | element 3, asphere |
| 6 | 42.562 | d6 | air | asphere |
| 7 | 6.027 | 1.65 | 1.48749 / 70.44 | element 4 |
| 8 | 22.029 | 0.4 | air |  |
| 9 | infinity | 0.4 | air | stop |
| 10 | 5.506 | 3.745 | 1.48749 / 70.44 | element 5 |
| 11 | -5.158 | 0.144 | air |  |
| 12 | -4.419 | 2.404 | 1.84666 / 23.82 | element 6, asphere |
| 13 | -8.557 | d13 | air | asphere |
| 14 | infinity | 4.2 | 1.54426 / 69.6 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -3.6037E-04 | 6.1222E-05 | -9.3657E-06 | 9.8907E-07 | -2.6007E-08 |
| 6 | 0 | -1.4328E-03 | 1.1578E-04 | -2.6863E-05 | 2.6675E-06 | -9.9213E-08 |
| 12 | 0 | -2.5302E-04 | -5.1788E-04 | 4.3083E-04 | -1.0673E-04 | 9.4595E-06 |
| 13 | 0 | 1.601E-03 | -9.4927E-04 | 5.6477E-04 | -1.3114E-04 | 1.1264E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.3 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 5.5 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 9.4 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
