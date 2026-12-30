# Camera lens, 10 elements, 28.46 mm, f/2.04

- lens: US5559638A/embodiment-5
- source: US5559638A
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 28.46
- f_number: 2.04
- half_field_deg: 37.88
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system #6". It has 10
elements and one aspheric surface. The focal length is 28.46 mm at f/2.04, with a half field of
37.88 degrees. The table gives it focused at infinity and at one near distance, to a magnification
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
- Half field: 37.88 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d4 | d11 | d19 |
|---|---|---|---|---|
| 1 | infinity | 2.391 | 1.972 | 36.918934 |
| 2 | 150.52 | 0.547 | 0.548 | 42.161455 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.6658 | 2.2881 | 1.816 / 46.62 | element 1 |
| 2 | 22.8214 | 8.2817 | air |  |
| 3 | 127.6934 | 3.7946 | 1.80518 / 25.43 | element 2 |
| 4 | -202.067 | d4 | air |  |
| 5 | 98.0057 | 1.7934 | 1.60311 / 60.7 | element 3 |
| 6 | 26.4413 | 6.8366 | air |  |
| 7 | -52.3455 | 1.7939 | 1.59551 / 39.21 | element 4 |
| 8 | 126.9261 | 0.15 | air |  |
| 9 | 35.2768 | 7.0918 | 1.83481 / 42.72 | element 5 |
| 10 | -28.8419 | 1.7931 | 1.7552 / 27.51 | element 6 |
| 11 | -69.9 | d11 | air |  |
| 12 | 25.8777 | 2.9897 | 1.7725 / 49.66 | element 7 |
| 13 | 37.6353 | 6.6994 | air |  |
| 14 | infinity | 6.2338 | air | stop |
| 15 | -18.4109 | 1.7953 | 1.7552 / 27.51 | element 8 |
| 16 | 72.7063 | 3.6366 | 1.6779 / 55.33 | element 9 |
| 17 | -42.7657 | 0.9774 | air | asphere |
| 18 | -850.7289 | 5.8926 | 1.7725 / 49.66 | element 10 |
| 19 | -22.0879 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | 2.7828E-05 | 4.2208E-08 | -6.7992E-11 | -2.3513E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.46 | mm | 0.114 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 4, 11 of the patent change with the object distance. The table gives all
  printed settings.
- The patent prints neither the object distance nor the image distance of the near setting. Both
  were calculated from the printed magnification of -1/5.6.
