# Zoom lens, 5 elements, 22.3 to 45.1 mm, f/5.9 to 9.2

- lens: US5991095A/embodiment-1
- source: US5991095A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 22.3 to 45.1
- f_number: 5.9 to 9.2
- half_field_deg: 37.3 to 20.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Compact two-group zoom lens". It has 5
elements and 4 aspheric surfaces. The focal length is 22.3 to 45.1 mm at f/5.9 to 9.2, with a half
field of 37.3 to 20.9 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 22.3 | 5.9 | 37.3 | 8.13 | 6.518053 |
| 2 | 45.1 | 9.2 | 20.9 | 4 | 26.859057 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.874 | 0.9 | 1.84665 / 23.9 | element 1 |
| 2 | -25.977 | 1.49 | air |  |
| 3 | 250 | 1.2 | 1.49023 / 57.5 | element 2, asphere |
| 4 | 276.655 | 1.04 | air | asphere |
| 5 | 22.3397 | 3.4 | 1.48749 / 70.4 | element 3 |
| 6 | -7.537 | d6 | air |  |
| 7 | -20.333 | 2.23 | 1.49023 / 57.5 | element 4, asphere |
| 8 | -11.45 | 2.055 | air | asphere |
| 9 | -5.983 | 1 | 1.713 / 53.9 | element 5 |
| 10 | -37.468 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -8.526813 | -6.775195E-04 | -2.720918E-06 | -4.290919E-07 | 5.283378E-10 |
| 4 | -0.2813456 | 4.509014E-06 | 7.671375E-06 | 1.024648E-07 | -2.267622E-11 |
| 7 | -24.46723 | -2.315072E-04 | 3.615716E-05 | -1.25635E-06 | 2.303E-08 |
| 8 | -10.213355 | -1.001088E-03 | 3.580379E-05 | -1.019483E-06 | 9.534009E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.3 | mm | 0.0892 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 45.1 | mm | 0.18 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
