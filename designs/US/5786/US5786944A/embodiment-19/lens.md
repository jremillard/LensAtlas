# Zoom lens, 8 elements, 82 to 158 mm, f/4.6 to 5.7

- lens: US5786944A/embodiment-19
- source: US5786944A
- example: Embodiment 19, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82 to 158
- f_number: 4.6 to 5.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 82 to 158 mm at f/4.6 to 5.7. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 82 | 4.6 | not given | 5.128 | 18.936 | 29.822033 |
| 2 | 120 | 5.2 | not given | 16.319 | 7.745 | 54.088358 |
| 3 | 158 | 5.7 | not given | 21.887 | 1 | 78.668435 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.774 | 4.9 | 1.691 / 54.75 | element 1 |
| 2 | -734.214 | 0.9 | air |  |
| 3 | 1135.048 | 1 | 1.80518 / 25.43 | element 2 |
| 4 | 61.587 | d4 | air |  |
| 5 | infinity | 2 | air | stop |
| 6 | -19.512 | 1 | 1.48749 / 70.44 | element 3 |
| 7 | -99.455 | 2.5 | air |  |
| 8 | -26.84 | 2.4 | 1.67339 / 29.25 | element 4 |
| 9 | -18.643 | 4.5 | air |  |
| 10 | 67.466 | 4.1 | 1.51728 / 69.43 | element 5 |
| 11 | -20.737 | 0.81 | 1.75 / 25.14 | element 6 |
| 12 | -36.181 | d12 | air | asphere |
| 13 | -28.411 | 1.8 | 1.8335 / 21 | element 7, asphere |
| 14 | -20.858 | 0.4 | air |  |
| 15 | -19.368 | 0.8 | 1.7545 / 51.57 | element 8 |
| 16 | -136.49 | d16 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 12 | 0 | 0.0000041519 | -0.0000000019986 | -0.000000000027913 | -0.00000000000011359 | 0.0000000000000014355 |
| 13 | 0 | 0.0000022402 | 0.000000014821 | 0.000000000012811 | -0.000000000000026781 | -0.000000000000002003 |
| 16 | 0 | -0.0000032367 | -0.000000019044 | 0.00000000014468 | 0.000000000004526 | -0.000000000000042698 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | lens table of Embodiment 19 in text.md |
| f_2 | focal length | position 2 | 120 | mm | 0.48 | printed | lens table of Embodiment 19 in text.md |
| f_3 | focal length | position 3 | 158 | mm | 0.632 | printed | lens table of Embodiment 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
