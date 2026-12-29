# Zoom lens, 13 elements, 8.2 to 47.6 mm, f/2 to 19.9

- lens: US5627682A/embodiment-1
- source: US5627682A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.2 to 47.6
- f_number: 2 to 19.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 13 elements and
3 aspheric surfaces. The focal length is 8.2 to 47.6 mm at f/2 to 19.9. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d13 | d15 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 8.2 | 2 | not given | 1.5 | 12.6089 | 13.7773 | 12.970921 |
| 2 | 19.9 | 8.2 | not given | 14.3594 | 2.0003 | 11.5265 | 12.970658 |
| 3 | 47.6 | 19.9 | not given | 20.9764 | 5.7098 | 1.2 | 12.971096 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.188 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | 51.8853 | 5.9 | 1.48749 / 70.2 | element 2 |
| 3 | -1535.8212 | 0.1 | air |  |
| 4 | 49.2677 | 5 | 1.497 / 81.61 | element 3 |
| 5 | 1888.7493 | 0.1 | air |  |
| 6 | 28.7046 | 5 | 1.497 / 81.61 | element 4 |
| 7 | 82.483 | d7 | air |  |
| 8 | 106.3574 | 1 | 1.726 / 53.56 | element 5 |
| 9 | 9.5176 | 5.0884 | air |  |
| 10 | -40.6272 | 1 | 1.726 / 53.56 | element 6 |
| 11 | 26.9286 | 0.2 | air |  |
| 12 | 17.5667 | 3 | 1.7847 / 26.3 | element 7 |
| 13 | -129.1473 | d13 | air |  |
| 14 | -23.4685 | 1 | 1.497 / 81.61 | element 8, asphere |
| 15 | 53.6635 | d15 | air |  |
| 16 | infinity | 1 | air | stop |
| 17 | 10.8941 | 3.7165 | 1.741 / 52.68 | element 9 |
| 18 | -39.3388 | 0.8 | 1.6668 / 33.04 | element 10 |
| 19 | 22.5679 | 0.1 | air |  |
| 20 | 13.9111 | 2.0007 | 1.618 / 63.38 | element 11, asphere |
| 21 | 63.5195 | 2.6924 | air |  |
| 22 | -163.0838 | 1.1 | 1.74 / 28.29 | element 12 |
| 23 | 8.3648 | 0.6817 | air | asphere |
| 24 | 12.0935 | 2 | 1.741 / 52.68 | element 13 |
| 25 | -20.106 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 14 | 0 | 1.9769E-05 | -5.8163E-09 |
| 20 | 0 | -1.8948E-04 | -1.8455E-06 |
| 23 | 0 | 4.5379E-05 | -3.1022E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.2 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 19.9 | mm | 0.0796 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 47.6 | mm | 0.19 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
