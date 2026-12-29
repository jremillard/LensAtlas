# Zoom lens, 15 elements, 20.2 to 140.4 mm, f/4.65 to 5.85

- lens: US6249383B1/embodiment-2
- source: US6249383B1
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.2 to 140.4
- f_number: 4.65 to 5.85
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Image taking optical system". It has 15 elements
and 4 aspheric surfaces. The focal length is 20.2 to 140.4 mm at f/4.65 to 5.85. The table gives 3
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
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d26 | d34 |
|---|---|---|---|---|---|---|---|---|
| 1 | 20.2 | 4.65 | not given | 1.5 | 15.741 | 6.55 | 1.731 | 2.636196 |
| 2 | 54 | 5.55 | not given | 18.054 | 7.622 | 3.307 | 20.594 | 2.635079 |
| 3 | 140.4 | 5.85 | not given | 32.384 | 1.5 | 0.7 | 35.822 | 2.644907 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.166 | 1.4 | 1.8335 / 21 | element 1 |
| 2 | 56.497 | 6.15 | 1.4931 / 83.58 | element 2 |
| 3 | -319.06 | 0.1 | air |  |
| 4 | 39.303 | 4.65 | 1.60311 / 60.74 | element 3 |
| 5 | 109.947 | d5 | air |  |
| 6 | 109.947 | 1.3 | 1.76683 / 49.47 | element 4, asphere |
| 7 | 14.774 | 4.5 | air |  |
| 8 | -32.796 | 0.9 | 1.7545 / 51.57 | element 5 |
| 9 | 28.512 | 0.08 | air |  |
| 10 | 23.14 | 2.95 | 1.8335 / 21 | element 6 |
| 11 | -104.975 | 0.6 | air |  |
| 12 | -62.052 | 0.8 | 1.6968 / 56.47 | element 7 |
| 13 | 51.335 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 18.507 | 3.85 | 1.51742 / 52.15 | element 8 |
| 16 | -56.171 | 0.08 | air |  |
| 17 | 18.468 | 3.25 | 1.48749 / 70.44 | element 9 |
| 18 | -360.023 | 1.65 | air |  |
| 19 | -26.148 | 0.9 | 1.84666 / 23.82 | element 10 |
| 20 | 58.214 | d20 | air |  |
| 21 | 16.626 | 4.55 | 1.51742 / 52.15 | element 11 |
| 22 | -24.842 | 3.35 | air |  |
| 23 | -19.913 | 1.3 | 1.76683 / 49.47 | element 12, asphere |
| 24 | 1607.252 | 0.95 | air | asphere |
| 25 | 222.986 | 1.25 | 1.67339 / 29.25 | element 13 |
| 26 | -85.731 | d26 | air |  |
| 27 | 32.298 | 4.194 | 1.62346 / 32.23 | element 14 |
| 28 | 1607.174 | 2.54 | air |  |
| 29 | 171.729 | 1.1 | 1.84666 / 23.82 | element 15 |
| 30 | 31.216 | 2.5 | air | asphere |
| 31 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 32 | infinity | 0.5 | air |  |
| 33 | infinity | 13.8 | 1.5168 / 64.2 |  |
| 34 | infinity | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -0.9 | -2.9128E-07 | -5.3706E-08 | 7.132E-10 | -3.7618E-12 | 5.7958E-15 |
| 23 | -0.9 | 1.9235E-05 | -4.3123E-07 | 6.6528E-09 | -1.1019E-10 | -3.5292E-13 |
| 24 | -0.9 | 1.1942E-04 | -1.1184E-07 | 4.4019E-09 | -3.1761E-11 | -7.7476E-13 |
| 30 | -0.9 | -4.1378E-07 | 1.0694E-08 | -2.3259E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.2 | mm | 0.0808 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 54 | mm | 0.216 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 140.4 | mm | 0.562 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
