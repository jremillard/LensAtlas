# Projection lens, 8 elements, 139.1 mm, f/1.1

- lens: US5212597A/embodiment-2
- source: US5212597A
- example: Embodiment 2, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 139.1
- f_number: 1.1
- half_field_deg: not given
- magnification: -0.043859649122807015
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Projection lens system for
projectors". It has 8 elements and 8 aspheric surfaces. The focal length is 139.1 mm at f/1.1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3353.29 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 231.75 | 9 | 1.49217 / 57.2 | element 1, asphere |
| 2 | 3799.33 | 32.46 | air | asphere |
| 3 | -102.49 | 8 | 1.49217 / 57.2 | element 2, asphere |
| 4 | -111.54 | 14.23 | air | asphere |
| 5 | infinity | 4.5 | 1.60422 / 34.9 | element 3 |
| 6 | 164.61 | 3.18 | air |  |
| 7 | 126.42 | 38.48 | 1.61656 / 62.1 | element 4 |
| 8 | -153.33 | 4.5 | 1.68733 / 30.8 | element 5 |
| 9 | -3689.56 | 0.98 | air |  |
| 10 | 109.24 | 22.5 | 1.61668 / 62.1 | element 6 |
| 11 | -1578.56 | 36.13 | air |  |
| 12 | -561.78 | 7 | 1.49217 / 57.2 | element 7, asphere |
| 13 | -258.07 | 40.72 | air | asphere |
| 14 | -61.097 | 4.9 | 1.49217 / 57.2 | element 8, asphere |
| 15 | 4171.73 | 5.4 | air | asphere |
| 16 | infinity | 6.5 | 1.54212 |  |
| 17 | infinity | 4.81 | 1.43 |  |
| 18 | infinity | 5.75 | 1.57125 |  |
| 19 | infinity | 0.270296 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.5121901E-07 | -1.0974252E-11 | -1.2666195E-15 | -1.9597814E-19 |
| 2 | 0 | 2.1387507E-08 | 8.2029713E-13 | -5.913156E-16 | -1.1392936E-19 |
| 3 | 0 | 6.1059933E-07 | -7.67832E-11 | 6.7662864E-15 | -1.3181279E-19 |
| 4 | 0 | 4.1216113E-07 | -7.4671053E-11 | 6.3753801E-15 | -2.8132982E-19 |
| 12 | 0 | -7.5965096E-07 | 3.1655739E-11 | -6.1771881E-16 | 1.9545892E-20 |
| 13 | 0 | -4.0194295E-07 | -1.0225428E-11 | 3.5428137E-14 | -1.1481523E-17 |
| 14 | 0 | 1.0446466E-07 | -1.6948798E-10 | 9.3757217E-14 | -1.969995E-17 |
| 15 | 0 | -3.2063855E-09 | -3.5672285E-11 | 4.6550273E-15 | 3.8694328E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 139.1 | mm | 0.556 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints a projection magnification of 22.8; the light runs here from the screen to the
  picture tube, so it is, -0.043859649122807015, and no object distance. The object distance was
  calculated from it.
