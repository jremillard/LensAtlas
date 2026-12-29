# Zoom lens, 7 elements, 28.8 to 101.8 mm, f/4.1 to 8.2

- lens: US5539582A/embodiment-10
- source: US5539582A
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 101.8
- f_number: 4.1 to 8.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 7 elements and 3
aspheric surfaces. The focal length is 28.8 to 101.8 mm at f/4.1 to 8.2. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.1 | not given | 22.827 | 14.137 | 8.407434 |
| 2 | 54.2 | 6.1 | not given | 15.674 | 5.252 | 35.056395 |
| 3 | 101.8 | 8.2 | not given | 2.9 | 3.1 | 67.567136 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 606.516 | 1.1 | 1.78831 / 47.31 | element 1 |
| 2 | 18.77 | 2.05 | air |  |
| 3 | 20.712 | 4.8 | 1.74 / 28.26 | element 2 |
| 4 | 57.592 | d4 | air |  |
| 5 | 13.312 | 3.8 | 1.51728 / 69.43 | element 3, asphere |
| 6 | 4913.039 | 0.5 | air | asphere |
| 7 | -222.676 | 4.05 | 1.84666 / 23.82 | element 4 |
| 8 | 16.928 | 1.25 | air |  |
| 9 | 26.11 | 3.8 | 1.66446 / 35.84 | element 5 |
| 10 | -22.108 | 1.7 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -46.71 | 4.05 | 1.5834 / 30.23 | element 6, asphere |
| 13 | -18.957 | 3.5 | air |  |
| 14 | -11.89 | 1 | 1.72 / 50.31 | element 7 |
| 15 | -106.553 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -3.0969E-05 | 3.9646E-07 | -3.3033E-08 | 5.9062E-10 | -5.4401E-12 |
| 6 | 0 | 3.4361E-05 | 2.4315E-10 | -1.9905E-08 | 3.734E-10 | -4.0838E-12 |
| 12 | 0 | 3.4876E-05 | -3.5833E-07 | 1.1263E-08 | -1.1036E-10 | 4.9678E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 54.2 | mm | 0.217 | printed | lens table of Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 101.8 | mm | 0.407 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
