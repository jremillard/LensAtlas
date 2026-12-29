# Zoom lens, 6 elements, 8.71 mm, f/2.89

- lens: US6611386B2/table-1
- source: US6611386B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.71
- f_number: 2.89
- half_field_deg: 30.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Three-group zoom lens". It has 6
elements and 4 aspheric surfaces. The focal length is 8.71 mm at f/2.89, with a half field of 30.6
degrees.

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
- Half field: 30.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 255.812 | 1.5 | 1.8061 / 40.7 | element 1, asphere |
| 2 | 8.466 | 2.78 | air |  |
| 3 | 11.891 | 2.12 | 1.84665 / 23.8 | element 2 |
| 4 | 20.532 | 22.46 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 13.892 | 2.31 | 1.48749 / 70.2 | element 3 |
| 7 | -29.094 | 0.15 | air |  |
| 8 | 7.485 | 2.64 | 1.497 / 81.6 | element 4, asphere |
| 9 | 110.925 | 2.54 | air | asphere |
| 10 | 15.877 | 0.8 | 1.84665 / 23.8 | element 5 |
| 11 | 5.132 | 6.93 | air |  |
| 12 | 12.96 | 1.98 | 1.68893 / 31.1 | element 6, asphere |
| 13 | 32.723 | 2 | air |  |
| 14 | infinity | 2 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.514251 | air | to the image |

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
| f | focal length |  | 8.71 | mm | 0.0348 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 11, 13 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
