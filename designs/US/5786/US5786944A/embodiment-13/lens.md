# Zoom lens, 9 elements, 82 to 234 mm, f/4.6 to 5.7

- lens: US5786944A/embodiment-13
- source: US5786944A
- example: Embodiment 13, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82 to 234
- f_number: 4.6 to 5.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 9 elements and 3
aspheric surfaces. The focal length is 82 to 234 mm at f/4.6 to 5.7. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 |
|---|---|---|---|---|---|---|
| 1 | 82 | 4.6 | not given | 9.737 | 11.538 | 29.103537 |
| 2 | 138 | 5.2 | not given | 32.164 | 5.884 | 46.119802 |
| 3 | 234 | 5.7 | not given | 37.729 | 1 | 91.849431 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.926 | 12 | 1.6398 / 34.55 | element 1 |
| 2 | 246.738 | 2 | air |  |
| 3 | 31.08 | 8.85 | 1.48749 / 70.44 | element 2 |
| 4 | 278.824 | 1.3 | 1.78472 / 25.7 | element 3 |
| 5 | 29.662 | d5 | air |  |
| 6 | -27.53 | 3 | 1.85 / 40.04 | element 4, asphere |
| 7 | 99.569 | 0.85 | air |  |
| 8 | infinity | 0.85 | air | stop |
| 9 | -98.291 | 5.5 | 1.51728 / 69.43 | element 5 |
| 10 | -17.029 | 0.1 | air |  |
| 11 | 41.613 | 4 | 1.48749 / 70.44 | element 6 |
| 12 | -21.925 | d12 | air |  |
| 13 | -108.562 | 0.75 | 1.805 / 40.97 | element 7, asphere |
| 14 | 23.084 | 1.95 | air |  |
| 15 | -144.723 | 0.75 | 1.85 / 40.04 | element 8 |
| 16 | 34.666 | 0.23 | air | asphere |
| 17 | 86.655 | 2.6 | 1.7985 / 22.6 | element 9 |
| 18 | -30.346 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -5.0885E-05 | -3.3844E-07 | 5.9822E-09 | -6.9159E-11 | 3.1293E-13 |
| 13 | 0 | -1.1983E-04 | 8.3127E-07 | -8.4355E-09 | 7.0463E-11 | -3.1428E-13 |
| 16 | 0 | -1.2509E-04 | 7.4056E-07 | -8.3283E-09 | 6.8124E-11 | -3.0883E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | lens table of Embodiment 13 in text.md |
| f_2 | focal length | position 2 | 138 | mm | 0.552 | printed | lens table of Embodiment 13 in text.md |
| f_3 | focal length | position 3 | 234 | mm | 0.936 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The table marks surface 5 as aspheric, the list of terms names r6. The picture is sharp only with
  surface 6.
