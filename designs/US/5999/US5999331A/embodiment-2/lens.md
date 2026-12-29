# Zoom lens, 5 elements, 20.6 to 48.7 mm, f/5.75 to 8.04

- lens: US5999331A/embodiment-2
- source: US5999331A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.6 to 48.7
- f_number: 5.75 to 8.04
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 5
aspheric surfaces. The focal length is 20.6 to 48.7 mm at f/5.75 to 8.04. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 20.6 | 5.75 | not given | 7.266 | 5.520966 |
| 2 | 31.6 | 6.5 | not given | 3.428 | 16.74066 |
| 3 | 48.7 | 8.04 | not given | 0.9 | 34.232697 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -189.296 | 1.4 | 1.84506 / 23.66 | element 1, asphere |
| 2 | 122.975 | 2 | air | asphere |
| 3 | infinity | 1.5 | air | stop |
| 4 | -10 | 1.082 | 1.80518 / 25.43 | element 2 |
| 5 | -11.639 | 0.1 | air |  |
| 6 | 217.658 | 2.6 | 1.48749 / 70.44 | element 3 |
| 7 | -6.585 | d7 | air | asphere |
| 8 | -37.34 | 2.5 | 1.5251 / 56.38 | element 4, asphere |
| 9 | -20.603 | 3.639 | air | asphere |
| 10 | -7.727 | 0.8 | 1.757 / 47.71 | element 5 |
| 11 | -42.292 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 6.5539E-04 | 1.3443E-05 | -1.1851E-06 | 1.4391E-07 | -6.1735E-09 | 0 |
| 2 | 0 | 1.1815E-03 | 1.9538E-05 | 1.1506E-06 | 4.9642E-08 | -3.6184E-09 | 0 |
| 7 | 0 | 1.8176E-04 | 1.0038E-06 | -5.0882E-07 | 6.3615E-08 | -2.043E-09 | 0 |
| 8 | 0 | 1.2704E-04 | -3.5933E-06 | 7.7203E-07 | -3.5793E-08 | 6.5063E-10 | -4.0251E-12 |
| 9 | 0 | -9.8152E-05 | -1.1394E-07 | 3.9404E-07 | -1.6456E-08 | 2.1391E-10 | -7.8179E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.6 | mm | 0.0824 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 31.6 | mm | 0.126 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 48.7 | mm | 0.195 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
