# Zoom lens, 13 elements, 22.5 to 85 mm, f/4.1 to 5.67

- lens: US5815321A/embodiment-8
- source: US5815321A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.5 to 85
- f_number: 4.1 to 5.67
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 13 elements and 3
aspheric surfaces. The focal length is 22.5 to 85 mm at f/4.1 to 5.67. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 22.5 | 4.1 | not given | 2 | 10.915 | 5.4 | 2 | 27.754955 |
| 2 | 50 | 5.21 | not given | 12.94 | 4.859 | 1.21 | 12.79 | 30.676741 |
| 3 | 85 | 5.67 | not given | 21.113 | 1.81 | 0.77 | 14.33 | 33.721307 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.973 | 1.3 | 1.8335 / 21 | element 1 |
| 2 | 45.93 | 6.1 | 1.58913 / 61.11 | element 2 |
| 3 | -702.662 | 0.1 | air |  |
| 4 | 28.536 | 4.5 | 1.7545 / 51.57 | element 3 |
| 5 | 57.563 | d5 | air |  |
| 6 | 37.359 | 1.1 | 1.834 / 37.05 | element 4 |
| 7 | 9.31 | 5.09 | air |  |
| 8 | -31.835 | 1 | 1.7545 / 51.57 | element 5 |
| 9 | 21.879 | 0.1 | air |  |
| 10 | 16.683 | 3.7 | 1.7985 / 22.6 | element 6 |
| 11 | -53.142 | 0.92 | air |  |
| 12 | -16.181 | 1.3 | 1.6968 / 56.47 | element 7 |
| 13 | -48.613 | d13 | air |  |
| 14 | infinity | 0.8 | air | stop |
| 15 | 25.67 | 3.35 | 1.6228 / 56.88 | element 8 |
| 16 | -25.589 | 0.1 | air |  |
| 17 | 24.697 | 5 | 1.51742 / 52.15 | element 9 |
| 18 | -12.261 | 1.34 | 1.80741 / 31.59 | element 10 |
| 19 | 62.995 | d19 | air |  |
| 20 | 29.336 | 4.76 | 1.51742 / 52.15 | element 11 |
| 21 | -17.73 | 1.62 | air |  |
| 22 | -128.799 | 1.44 | 1.8075 / 35.43 | element 12, asphere |
| 23 | 33.411 | d23 | air |  |
| 24 | -79.926 | 1.2 | 1.7545 / 51.57 | element 13, asphere |
| 25 | -97.712 | d25 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 22 | -0.9 | -7.1812E-05 | -2.8122E-07 | 8.4356E-12 | -1.0626E-11 | 4.3861E-14 |
| 24 | -0.9 | -4.7694E-07 | -1.801E-09 | 3.3985E-11 | 0.00000000000026742 | 7.5806E-16 |
| 25 | -0.9 | -2.635E-07 | -3.5172E-09 | -6.0502E-11 | -1.3052E-13 | 6.1965E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.5 | mm | 0.09 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 85 | mm | 0.34 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints eps = 0.10000 for all three aspheres, so K = -0.9. In its other embodiments eps
  is 1.0000, so this may be a misprint. The difference is very small.
