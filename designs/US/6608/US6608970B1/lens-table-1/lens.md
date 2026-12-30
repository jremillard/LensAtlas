# Zoom lens, 8 elements, 39.3 to 124.06 mm, f/5.6 to 12.8

- lens: US6608970B1/lens-table-1
- source: US6608970B1
- example: Lens table 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 124.06
- f_number: 5.6 to 12.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system and camera using the
same". It has 8 elements and one aspheric surface. The focal length is 39.3 to 124.06 mm at f/5.6 to
12.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 39.3 | 5.6 | not given | 12.72 | 8.263866 |
| 2 | 69.8 | 8 | not given | 5.68 | 32.376014 |
| 3 | 124.06 | 12.8 | not given | 1.7 | 75.3889 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.311 | 2.05 | 1.6393 / 44.87 | element 1 |
| 2 | 108.4682 | 1.3427 | air |  |
| 3 | -16.7203 | 1.9949 | 1.834 / 37.16 | element 2 |
| 4 | 24.0456 | 4.6334 | 1.48749 / 70.23 | element 3 |
| 5 | -14.8916 | 0.6751 | air |  |
| 6 | 42.7697 | 1.1 | 1.834 / 37.16 | element 4 |
| 7 | 18.3712 | 3.05 | 1.59551 / 39.24 | element 5 |
| 8 | -22.8087 | 1 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -112.6192 | 2.2 | 1.52542 / 55.78 | element 6 |
| 11 | -1992.616 | 0.35 | air | asphere |
| 12 | -399.7842 | 2 | 1.6398 / 34.46 | element 7 |
| 13 | -43.1727 | 5.1239 | air |  |
| 14 | -10.78 | 1.5083 | 1.7725 / 49.6 | element 8 |
| 15 | -49.8745 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -6.4214E-05 | -4.3211E-07 | -8.0392E-10 | -2.8158E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Lens table 1 in text.md |
| f_2 | focal length | position 2 | 69.8 | mm | 0.279 | printed | lens table of Lens table 1 in text.md |
| f_3 | focal length | position 3 | 124.06 | mm | 0.496 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
