# Zoom lens, 7 elements, 28.8 to 101.9 mm, f/4.1 to 8.2

- lens: US5539582A/embodiment-7
- source: US5539582A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 101.9
- f_number: 4.1 to 8.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 7 elements and 3
aspheric surfaces. The focal length is 28.8 to 101.9 mm at f/4.1 to 8.2. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d5 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.1 | not given | 17.162 | 5.7 | 14.118 | 8.432836 |
| 2 | 54.2 | 6.1 | not given | 9.986 | 5.7 | 5.248 | 35.11482 |
| 3 | 101.9 | 8.2 | not given | 2.3 | 0.6 | 3.1 | 67.698997 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 606.516 | 1.1 | 1.78831 / 47.32 | element 1 |
| 2 | 18.766 | 2.05 | air |  |
| 3 | 20.729 | 4.8 | 1.74 / 28.26 | element 2 |
| 4 | 57.757 | d4 | air |  |
| 5 | infinity | d5 | air |  |
| 6 | 13.311 | 3.8 | 1.51728 / 69.43 | element 3, asphere |
| 7 | 4989.519 | 0.5 | air | asphere |
| 8 | -224.009 | 4.05 | 1.84666 / 23.82 | element 4 |
| 9 | 16.925 | 1.25 | air |  |
| 10 | 26.126 | 3.8 | 1.66446 / 35.84 | element 5 |
| 11 | -22.103 | 1.7 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -46.488 | 4.05 | 1.5834 / 30.23 | element 6, asphere |
| 14 | -19.003 | 3.5 | air |  |
| 15 | -11.902 | 1 | 1.72 / 50.31 | element 7 |
| 16 | -104.983 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -2.9926E-05 | 3.3426E-07 | -3.2306E-08 | 5.9764E-10 | -5.5497E-12 |
| 7 | 0 | 3.5204E-05 | -8.204E-08 | -1.8379E-08 | 3.7274E-10 | -4.1948E-12 |
| 13 | 0 | 3.3856E-05 | -2.7886E-07 | 8.9087E-09 | -7.9899E-11 | 3.5641E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 54.2 | mm | 0.217 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 101.9 | mm | 0.408 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
