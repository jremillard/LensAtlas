# Zoom lens, 12 elements, 28.8 to 82 mm, f/4.1 to 5.8

- lens: US5815321A/embodiment-4
- source: US5815321A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 82
- f_number: 4.1 to 5.8
- half_field_deg: 31 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 12 elements and one
aspheric surface. The focal length is 28.8 to 82 mm at f/4.1 to 5.8, with a half field of 31 to 12
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.1 | 31 | 3.4 | 10.712 | 3.65 | 28.945661 |
| 2 | 53.5 | 4.9 | not given | 13.522 | 4.278 | 1.55 | 42.478419 |
| 3 | 82 | 5.8 | 12 | 22.329 | 1 | 0.75 | 51.554453 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.49 | 2 | 1.84666 / 23.82 | element 1 |
| 2 | 49 | 6.6 | 1.5168 / 64.2 | element 2 |
| 3 | -253.588 | 0.1 | air |  |
| 4 | 31.982 | 2.723 | 1.72 / 50.31 | element 3 |
| 5 | 52.641 | d5 | air |  |
| 6 | 52.641 | 1.1 | 1.805 / 40.97 | element 4 |
| 7 | 11.955 | 3.886 | air |  |
| 8 | -59.054 | 1.1 | 1.805 / 40.97 | element 5 |
| 9 | 58.808 | 0.1 | air |  |
| 10 | 21.363 | 2.569 | 1.8335 / 21 | element 6 |
| 11 | 318.494 | 1.583 | air |  |
| 12 | -16.476 | 1 | 1.48749 / 70.44 | element 7 |
| 13 | -40.87 | d13 | air |  |
| 14 | infinity | 0.8 | air | stop |
| 15 | 22.211 | 2.673 | 1.781 / 44.55 | element 8 |
| 16 | -121.973 | 0.1 | air |  |
| 17 | 54.427 | 3.894 | 1.48749 / 70.44 | element 9 |
| 18 | -16.631 | 0.55 | air |  |
| 19 | -13.916 | 1.404 | 1.80518 / 25.43 | element 10 |
| 20 | -54.389 | d20 | air |  |
| 21 | 43.817 | 3.633 | 1.58913 / 61.11 | element 11 |
| 22 | -17.679 | 3.192 | air |  |
| 23 | -24.378 | 1.4 | 1.7725 / 49.77 | element 12, asphere |
| 24 | 48.189 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 23 | 0 | -1.0399E-04 | -8.3377E-08 | -1.7037E-08 | 4.0368E-10 | -3.5927E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 53.5 | mm | 0.214 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 82 | mm | 0.328 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
