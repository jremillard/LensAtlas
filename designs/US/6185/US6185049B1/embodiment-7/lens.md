# Zoom lens, 5 elements, 22.72 to 88.78 mm, f/5.75 to 11

- lens: US6185049B1/embodiment-7
- source: US6185049B1
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.72 to 88.78
- f_number: 5.75 to 11
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 22.72 to 88.78 mm at f/5.75 to 11. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 22.72 | 5.75 | not given | 3.64 | 8.064 | 7.252454 |
| 2 | 63.69 | 8.86 | not given | 12.052 | 1.702 | 37.026107 |
| 3 | 88.78 | 11 | not given | 13.122 | 0.501 | 55.658006 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.253 | 0.9 | 1.84666 / 23.83 | element 1 |
| 2 | -31.498 | 0.1 | air |  |
| 3 | 10.769 | 2.6 | 1.48749 / 70.44 | element 2 |
| 4 | 25.772 | d4 | air |  |
| 5 | infinity | 1.111 | air | stop |
| 6 | -12.34 | 1.319 | 1.84506 / 23.66 | element 3, asphere |
| 7 | -13.536 | 1 | air | asphere |
| 8 | -14.468 | 2.2 | 1.60738 / 56.71 | element 4 |
| 9 | -6.263 | d9 | air |  |
| 10 | -20.164 | 0.9 | 1.691 / 54.75 | element 5, asphere |
| 11 | 19.844 | d11 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -8.8959678E-04 | -3.2856926E-05 | -1.895191E-06 | 1.7548275E-07 | 0 |
| 7 | 0 | -4.0120682E-05 | -2.9747786E-05 | 8.9205413E-07 | 5.0419073E-08 | 0 |
| 10 | -11.4224 | -9.8396692E-04 | 1.0588221E-05 | 5.3489966E-07 | -1.7319123E-08 | 1.4755649E-10 |
| 11 | 0 | -9.8107264E-04 | 2.1966925E-05 | -2.5160208E-07 | 1.1214462E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.72 | mm | 0.0909 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 63.69 | mm | 0.255 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 88.78 | mm | 0.355 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
