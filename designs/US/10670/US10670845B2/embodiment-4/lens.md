# Zoom lens, 23 elements, 11 mm, f/2.1

- lens: US10670845B2/embodiment-4
- source: US10670845B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11
- f_number: 2.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 23 elements and one aspheric surface. The focal length is 11 mm at f/2.1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1048.292 | 3 | 1.8061 / 40.9 | element 1 |
| 2 | 171.892 | 1.02 | air |  |
| 3 | 172.183 | 13.29 | 1.43387 / 95.1 | element 2 |
| 4 | -504.624 | 10.94 | air |  |
| 5 | 181.778 | 9.37 | 1.43387 / 95.1 | element 3 |
| 6 | 1837.612 | 0.2 | air |  |
| 7 | 169.002 | 9.75 | 1.43387 / 95.1 | element 4 |
| 8 | 1453.341 | 0.2 | air |  |
| 9 | 123.713 | 8.72 | 1.43387 / 95.1 | element 5 |
| 10 | 326.92 | 0.73 | air |  |
| 11 | 142.404 | 1 | 1.90366 / 31.3 | element 6, asphere |
| 12 | 27.189 | 7.68 | air |  |
| 13 | -61.256 | 0.9 | 1.816 / 46.6 | element 7 |
| 14 | 43.006 | 0.7 | air |  |
| 15 | 38.788 | 6.78 | 1.8081 / 22.8 | element 8 |
| 16 | -40.973 | 1.46 | air |  |
| 17 | -28.42 | 1.1 | 1.816 / 46.6 | element 9 |
| 18 | -188.867 | 142.57 | air |  |
| 19 | -66.394 | 1.3 | 1.7725 / 49.6 | element 10 |
| 20 | 111.81 | 3.6 | 1.84666 / 23.8 | element 11 |
| 21 | -810.403 | 8.54 | air |  |
| 22 | -232.668 | 4.18 | 1.60738 / 56.8 | element 12 |
| 23 | -68.053 | 0.15 | air |  |
| 24 | 187.852 | 5.04 | 1.51823 / 58.9 | element 13 |
| 25 | -147.895 | 5.56 | air |  |
| 26 | infinity | 1 | air | stop |
| 27 | 52.47 | 8.94 | 1.48749 / 70.2 | element 14 |
| 28 | -97.136 | 1.5 | 1.883 / 40.8 | element 15 |
| 29 | -147.088 | 0.15 | air |  |
| 30 | 34.301 | 9.05 | 1.48749 / 70.2 | element 16 |
| 31 | -139.386 | 1.5 | 1.834 / 37.2 | element 17 |
| 32 | 31.29 | 50 | air |  |
| 33 | 92.165 | 5.96 | 1.57501 / 41.5 | element 18 |
| 34 | -47.014 | 0.2 | air |  |
| 35 | 64.136 | 1.2 | 1.816 / 46.6 | element 19 |
| 36 | 34.197 | 3.93 | 1.51742 / 52.4 | element 20 |
| 37 | 163.804 | 0.5 | air |  |
| 38 | 120.406 | 5.3 | 1.497 / 81.5 | element 21 |
| 39 | -31.687 | 1.2 | 1.883 / 40.8 | element 22 |
| 40 | 87.657 | 1 | air |  |
| 41 | 84.754 | 3.63 | 1.51823 / 58.9 | element 23 |
| 42 | -99.458 | 3.8 | air |  |
| 43 | infinity | 33 | 1.60859 / 46.4 |  |
| 44 | infinity | 13.2 | 1.5168 / 64.2 |  |
| 45 | infinity | 8.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 23.4652 | 1.0078E-06 | -2.029E-09 | 8.13926E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 8.9 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 10, 12, 18, 21, 25, 32, 42 of the patent is variable. The lens is given at
  one setting only, the first that the patent prints.
