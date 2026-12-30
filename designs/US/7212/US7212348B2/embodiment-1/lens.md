# Zoom lens, 8 elements, 4.24 to 12 mm, f/2.8 to 5.5

- lens: US7212348B2/embodiment-1
- source: US7212348B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.24 to 12
- f_number: 2.8 to 5.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asia Optical Co., Inc. from the patent "Compact zoom lens system". It has 8 elements
and 8 aspheric surfaces. The focal length is 4.24 to 12 mm at f/2.8 to 5.5. The table gives 3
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
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d5 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 4.24 | 2.8 | not given | 2.013 | 6.18 | 0.837 | 3.4 |
| 2 | 7.92 | 4.2 | not given | 1.068 | 3.183 | 6.103 | 2.04 |
| 3 | 12 | 5.5 | not given | 1.46 | 0.432 | 9.694 | 0.85 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.2 | 0.9 | 1.5435 / 56.8 | element 1, asphere |
| 2 | 2.9 | d2 | air | asphere |
| 3 | 4.847 | 1.35 | 1.7552 / 27.5 | element 2 |
| 4 | 6.18 | 0.08 | 1.52 / 52 | element 3 |
| 5 | 7.646 | d5 | air | asphere |
| 6 | infinity | 0.17 | air | stop |
| 7 | 3.82 | 0.07 | 1.52 / 52 | element 4, asphere |
| 8 | 3.4 | 1.8 | 1.772 / 49.6 | element 5 |
| 9 | -3.043 | 0.5 | 1.648 / 33.8 | element 6 |
| 10 | 3.53 | 0.3 | air |  |
| 11 | 3.862 | 0.8 | 1.5247 / 56.4 | element 7, conic |
| 12 | 5.3 | d12 | air | asphere |
| 13 | -320.264 | 1.3 | 1.5435 / 56.8 | element 8, asphere |
| 14 | -6.8 | d14 | air | asphere |
| 15 | infinity | 0.81 | 1.5163 / 64.1 | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.9887158 | -0.0074488106 | 0.00077844738 | -4.5872806e-05 | 1.4030697e-06 | -1.6783565e-08 |
| 2 | -1 | -0.0086551579 | 0.00078137776 | -4.0894304e-06 | -4.8335223e-06 | 2.4636571e-07 |
| 5 | 0 | 0.0014502427 | 3.9880677e-05 | 5.136139e-06 | 1.9498251e-06 | -2.0348965e-07 |
| 7 | -1 | -0.00087671866 | -0.00026827417 | 3.6387222e-05 | -2.9468502e-05 | 5.4989245e-06 |
| 11 | 2.316358 |  |  |  |  |  |
| 12 | 1.115277 | 0.017376582 | 0.0013473516 | 0.00021886545 | 6.7748502e-05 | -7.7808929e-06 |
| 13 | 0 | -0.0032903036 | 0.00040977156 | -4.3176411e-05 | -3.161855e-06 | 4.0486278e-07 |
| 14 | 1.115277 | 0.00079148725 | -0.00021741662 | 7.063048e-05 | -1.2230594e-05 | 6.2825963e-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.24 | mm | 0.017 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 7.92 | mm | 0.0317 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 12 | mm | 0.5 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- With all terms as printed the rays meet within 0.02 to 0.07 mm over the picture.
