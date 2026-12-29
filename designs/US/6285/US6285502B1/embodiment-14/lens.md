# Zoom lens, 13 elements, 80.2 to 305.9 mm, f/4.6 to 6.9

- lens: US6285502B1/embodiment-14
- source: US6285502B1
- example: Embodiment 14, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 80.2 to 305.9
- f_number: 4.6 to 6.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system having an image blur compensation
function". It has 13 elements and 2 aspheric surfaces. The focal length is 80.2 to 305.9 mm at f/4.6
to 6.9. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d19 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 80.2 | 4.6 | not given | 3.127 | 39.082 | 24.727 | 28.93316 |
| 2 | 235.1 | 6.5 | not given | 51.345 | 8.439 | 7.153 | 73.48132 |
| 3 | 305.9 | 6.9 | not given | 64.591 | 1.564 | 0.782 | 87.283752 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 158.114 | 1.955 | 1.85 / 40.04 | element 1 |
| 2 | 68.648 | 6.255 | 1.4931 / 83.58 | element 2 |
| 3 | -154.056 | 0.156 | air |  |
| 4 | 57.897 | 3.597 | 1.48749 / 70.44 | element 3 |
| 5 | 184.014 | d5 | air |  |
| 6 | -58.146 | 0.391 | 1.6968 / 56.47 | element 4 |
| 7 | 21.988 | 2.033 | 1.7552 / 27.51 | element 5 |
| 8 | 36.559 | 2.619 | air | asphere |
| 9 | 41.898 | 1.877 | 1.618 / 63.39 | element 6, asphere |
| 10 | -157.007 | d10 | air | stop |
| 11 | infinity | 1.407 | air |  |
| 12 | -923.532 | 1.173 | 1.84666 / 23.83 | element 7 |
| 13 | 38.53 | 2.111 | air |  |
| 14 | 189.888 | 2.346 | 1.5927 / 35.45 | element 8 |
| 15 | -66.538 | 1.095 | air |  |
| 16 | 63.084 | 1.877 | 1.5168 / 64.2 | element 9 |
| 17 | -240.098 | 0.078 | air |  |
| 18 | 39.252 | 3.518 | 1.48749 / 70.44 | element 10 |
| 19 | -48.315 | d19 | air |  |
| 20 | 212.197 | 0.938 | 1.7545 / 51.57 | element 11 |
| 21 | 27.379 | 2.58 | air |  |
| 22 | -171.245 | 2.502 | 1.67339 / 29.25 | element 12 |
| 23 | -20.48 | 0.938 | 1.6968 / 56.47 | element 13 |
| 24 | 370.701 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -6.1121E-06 | 9.5248E-09 | -5.1197E-11 | -4.8524E-13 | 3.8472E-15 |
| 9 | 0 | -6.9911E-06 | 9.5248E-09 | -5.1197E-11 | -4.8524E-13 | 3.8472E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 80.2 | mm | 0.321 | printed | lens table of Embodiment 14 in text.md |
| f_2 | focal length | position 2 | 235.1 | mm | 0.94 | printed | lens table of Embodiment 14 in text.md |
| f_3 | focal length | position 3 | 305.9 | mm | 1.22 | printed | lens table of Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
