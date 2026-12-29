# Zoom lens, 6 elements, 8.71 to 24.39 mm, f/2.89 to 4.57

- lens: US6611386B2/embodiment-1
- source: US6611386B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 8.71 to 24.39
- f_number: 2.89 to 4.57
- half_field_deg: 30.6 to 11.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Three-group zoom lens". It has 6
elements and 4 aspheric surfaces. The focal length is 8.71 to 24.39 mm at f/2.89 to 4.57, with a
half field of 30.6 to 11.3 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 8.71 | 2.89 | 30.6 | 22.46 | 2 | 1.514251 |
| 2 | 24.39 | 4.57 | 11.3 | 2.38 | 14.63 | 1.506121 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 255.812 | 1.5 | 1.8061 / 40.7 | element 1, asphere |
| 2 | 8.466 | 2.78 | air |  |
| 3 | 11.891 | 2.12 | 1.84665 / 23.8 | element 2 |
| 4 | 20.532 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 13.892 | 2.31 | 1.48749 / 70.2 | element 3 |
| 7 | -29.094 | 0.15 | air |  |
| 8 | 7.485 | 2.64 | 1.497 / 81.6 | element 4, asphere |
| 9 | 110.925 | 2.54 | air | asphere |
| 10 | 15.877 | 0.8 | 1.84665 / 23.8 | element 5 |
| 11 | 5.132 | 6.93 | air |  |
| 12 | 12.96 | 1.98 | 1.68893 / 31.1 | element 6, asphere |
| 13 | 32.723 | d13 | air |  |
| 14 | infinity | 2 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.00811E-05 | -6.72477E-07 | 1.71088E-08 | -1.21153E-10 |
| 8 | -0.26256 | -6.61141E-06 | 8.35925E-07 | -9.13114E-09 | -9.29535E-11 |
| 9 | 0.0011 | 2.02535E-04 | -3.42307E-07 | 4.36413E-09 | 7.26187E-12 |
| 12 | 0.10663 | 4.93598E-06 | 1.22683E-06 | -6.48252E-09 | -1.04199E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.71 | mm | 0.0348 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 24.39 | mm | 0.0976 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
