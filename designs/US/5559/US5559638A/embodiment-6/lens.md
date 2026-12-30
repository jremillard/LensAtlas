# Camera lens, 10 elements, 28.55 mm, f/2.04

- lens: US5559638A/embodiment-6
- source: US5559638A
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 28.55
- f_number: 2.04
- half_field_deg: 37.73
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system #6". It has 10
elements and one aspheric surface. The focal length is 28.55 mm at f/2.04, with a half field of
37.73 degrees. The table gives it focused at infinity and at one near distance, to a magnification
of -0.18.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.725 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d4 | d19 |
|---|---|---|---|
| 1 | infinity | 2.215 | 36.983588 |
| 2 | 153.42 | 0.565 | 42.384065 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.2609 | 2.26 | 1.804 / 46.57 | element 1 |
| 2 | 21.484 | 8.058 | air |  |
| 3 | 959.8483 | 3.9 | 1.84666 / 23.78 | element 2 |
| 4 | -82.6442 | d4 | air |  |
| 5 | 55.3987 | 1.9 | 1.60311 / 60.7 | element 3 |
| 6 | 31.6344 | 7.1133 | air |  |
| 7 | -38.4777 | 1.8 | 1.64769 / 33.8 | element 4 |
| 8 | -220.374 | 0.15 | air |  |
| 9 | 51.4223 | 6.894 | 1.804 / 46.57 | element 5 |
| 10 | -28.3015 | 2 | 1.80518 / 25.43 | element 6 |
| 11 | -40.826 | 3.9763 | air |  |
| 12 | 22.5868 | 2.8 | 1.7725 / 49.66 | element 7 |
| 13 | 25.9862 | 8.5681 | air |  |
| 14 | infinity | 4.6891 | air | stop |
| 15 | -18.1913 | 1.4902 | 1.80518 / 25.43 | element 8 |
| 16 | 107.53 | 3.4553 | 1.6779 / 55.33 | element 9 |
| 17 | -50.5628 | 0.15 | air | asphere |
| 18 | -461.0602 | 5.4843 | 1.83481 / 42.72 | element 10 |
| 19 | -21.1007 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | 2.6238E-05 | 2.1902E-08 | -6.4562E-11 | -2.9887E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.55 | mm | 0.114 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4 of the patent changes with the object distance. The table gives all
  printed settings.
- The patent prints neither the object distance nor the image distance of the near setting. Both
  were calculated from the printed magnification of -1/5.6.
