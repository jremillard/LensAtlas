# Zoom lens, 7 elements, 7.39 to 21.06 mm, f/1.96 to 3.73

- lens: US7626768B2/embodiment-22
- source: US7626768B2
- example: Embodiment 22, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.39 to 21.06
- f_number: 1.96 to 3.73
- half_field_deg: 32.56 to 11.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Casio Computer Co., Ltd. from the patent "Zoom lens and camera with zoom lens". It
has 7 elements and 4 aspheric surfaces. The focal length is 7.39 to 21.06 mm at f/1.96 to 3.73, with
a half field of 32.56 to 11.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 7.39 | 1.96 | 32.565 | 13.87 | 7.7 | 0.74 | 0.509052 |
| 2 | 12.48 | 2.62 | 19.815 | 5.97 | 8.76 | 3.31 | 0.495852 |
| 3 | 21.06 | 3.73 | 11.95 | 1.15 | 10.79 | 7 | 0.50757 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.869 | 0.72 | 1.81474 / 37.03 | element 1, asphere |
| 2 | 6.667 | 3.18 | air | asphere |
| 3 | 10.994 | 1.78 | 1.84666 / 23.78 | element 2 |
| 4 | 35.151 | 1.59 | air |  |
| 5 | -11.86 | 0.6 | 1.72916 / 54.66 | element 3 |
| 6 | -263.629 | d6 | air |  |
| 7 | 6.954 | 2.52 | 1.56907 / 71.3 | element 4, asphere |
| 8 | -18.119 | 0.71 | air | asphere |
| 9 | 11.113 | 0.66 | 1.92286 / 20.88 | element 5 |
| 10 | 6.443 | 2.65 | air |  |
| 11 | -44.977 | 1.3 | 1.51823 / 58.96 | element 6 |
| 12 | -8.568 | d12 | air |  |
| 13 | -9.935 | 0.6 | 1.48749 / 70.45 | element 7 |
| 14 | -30.569 | d14 | air |  |
| 15 | infinity | 0.64 | 1.54892 / 69.76 |  |
| 16 | infinity | 0.64 | air |  |
| 17 | infinity | 0.64 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 3.78966E-04 | -1.93884E-05 | 5.84045E-07 | -7.82448E-09 | 4.56451E-11 |
| 2 | 0 | 2.07611E-04 | -2.21333E-05 | 2.23132E-07 | 7.02082E-09 | -1.59634E-10 |
| 7 | 0 | -3.72392E-04 | -1.78195E-06 | -1.22161E-08 | -1.43045E-11 | 0 |
| 8 | 0 | 4.88425E-04 | -3.79645E-06 | 9.63737E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.39 | mm | 0.0296 | printed | lens table of Embodiment 22 in text.md |
| f_2 | focal length | position 2 | 12.48 | mm | 0.0499 | printed | lens table of Embodiment 22 in text.md |
| f_3 | focal length | position 3 | 21.06 | mm | 0.0842 | printed | lens table of Embodiment 22 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that the fourth lens element is "disposed right behind an aperture
  stop". It prints no distance, so the stop is put at surface 7, the front of that element.
