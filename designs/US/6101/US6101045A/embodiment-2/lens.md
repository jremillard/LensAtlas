# Zoom lens, 8 elements, 39.35 to 86.63 mm, f/3.56 to 7.84

- lens: US6101045A/embodiment-2
- source: US6101045A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.35 to 86.63
- f_number: 3.56 to 7.84
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 8 elements and one
aspheric surface. The focal length is 39.35 to 86.63 mm at f/3.56 to 7.84. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d11 | d17 |
|---|---|---|---|---|---|
| 1 | 39.35 | 3.56 | not given | 11.131 | 5.976588 |
| 2 | 58.5 | 5.3 | not given | 5.678 | 21.90368 |
| 3 | 86.63 | 7.84 | not given | 2.04 | 45.299533 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.696 | 3.2 | 1.54072 / 47.22 | element 1 |
| 2 | -5523.946 | 0.7 | air |  |
| 3 | -37.888 | 2.36 | 1.834 / 37.05 | element 2 |
| 4 | 44.635 | 3.79 | air |  |
| 5 | -104.751 | 1.7 | 1.584 / 31 | element 3, asphere |
| 6 | -124.708 | 2.24 | air |  |
| 7 | 42.602 | 3.65 | 1.4931 / 83.58 | element 4 |
| 8 | -18.189 | 1.2 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 44.912 | 1 | 1.5168 / 64.2 | element 5 |
| 11 | 170.569 | d11 | air |  |
| 12 | -31.515 | 2.7 | 1.70055 / 27.58 | element 6 |
| 13 | -18.608 | 3.81 | air |  |
| 14 | -17.762 | 1.5 | 1.805 / 40.97 | element 7 |
| 15 | -118.068 | 3.7 | air |  |
| 16 | -14.87 | 1.8 | 1.717 / 47.86 | element 8 |
| 17 | -28.071 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -4.0802208E-05 | -2.3185547E-07 | 2.1236418E-09 | -5.1349555E-11 | -5.2008093E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.35 | mm | 0.157 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 58.5 | mm | 0.234 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 86.63 | mm | 0.347 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
