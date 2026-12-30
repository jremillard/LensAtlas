# Miniature camera lens, 5 elements, 4.29 mm, f/2.1

- lens: US11733489B2/embodiment-4
- source: US11733489B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.29
- f_number: 2.1
- half_field_deg: 38.53
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Five-piece infrared single
wavelength lens system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.29 mm at
f/2.1, with a half field of 38.53 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2000 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.535 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.834 | 0.785 | 1.54 / 56 | element 1, asphere |
| 2 | 1.813 | 1.359 | air | asphere |
| 3 | infinity | 0.025 | air | stop |
| 4 | 11.138 | 2.122 | 1.54 / 56 | element 2, asphere |
| 5 | -1.914 | 0.033 | air | asphere |
| 6 | 7.288 | 1.285 | 1.64 / 22.5 | element 3, asphere |
| 7 | 1.862 | 0.436 | air | asphere |
| 8 | 4.796 | 1.944 | 1.69 / 53.2 | element 4, asphere |
| 9 | -5.307 | 0.04 | air | asphere |
| 10 | -16.725 | 0.558 | 1.64 / 22.5 | element 5, asphere |
| 11 | 29.332 | 1.085 | air | asphere |
| 12 | infinity | 0.3 | 1.52 / 64.2 |  |
| 13 | infinity | 2.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.8004 | 0.017605 | -0.0046804 | 0.00039942 | 3.6836e-05 | -3.0842e-05 | 6.1779e-06 | -4.3813e-07 |
| 2 | -0.075235 | 0.044391 | 0.0053929 | -0.0038366 | 0.0007615 | 0.0014384 | -0.00092273 | 0.00019933 |
| 4 | 20.173 | 0.0089612 | -0.010051 | 0.011991 | -0.0086366 | 0.0032395 | -0.0005506 | 2.9672e-05 |
| 5 | -0.70524 | 0.03715 | -0.019357 | 0.0074354 | -0.0020596 | 0.00030196 | -1.0752e-05 | -6.109e-07 |
| 6 | 4.3796 | -0.007564 | -0.0013425 | 0.0020917 | -0.0013933 | 0.00041796 | -5.936e-05 | 3.3298e-06 |
| 7 | -4.2584 | -0.015752 | 0.013571 | -0.0041846 | 0.00041577 | 0.00013853 | -5.0107e-05 | 4.9e-06 |
| 8 | -5.8959 | 0.00017611 | 0.0022411 | -0.0001003 | -4.3496e-05 |  |  |  |
| 9 | -0.13007 | 0.00039361 | -0.0014468 | 0.00032237 | 3.5032e-05 | -1.0904e-05 |  |  |
| 10 | -185.83 | -0.018686 | -8.5804e-05 | 1.1579e-05 | 0.00012675 | -7.3809e-06 | -1.6901e-06 | 9.3205e-08 |
| 11 | 157.26 | -0.00157 | -0.00093068 | 0.0006015 | -8.5972e-05 | 2.9712e-06 | 1.3616e-06 | -2.0003e-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.29 | mm | 0.052 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 4.335 mm and the patent prints 4.29. Real rays focus sharply at the
  printed image plane.
