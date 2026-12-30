# Zoom lens, 7 elements, 28.97 to 77.22 mm, f/5.79 to 9.65

- lens: US6597514B2/embodiment-2
- source: US6597514B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.97 to 77.22
- f_number: 5.79 to 9.65
- half_field_deg: 36.97 to 15.76
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide-angle zoom lens". It has 7 elements
and one aspheric surface. The focal length is 28.97 to 77.22 mm at f/5.79 to 9.65, with a half field
of 36.97 to 15.76 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 28.97 | 5.79 | 36.97 | 14.17 | 5.682517 |
| 2 | 49.72 | 7.98 | 23.72 | 6.38 | 26.870457 |
| 3 | 77.22 | 9.65 | 15.76 | 2.505 | 54.954871 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.063 | 1.73 | 1.834 / 37.16 | element 1 |
| 2 | -274.0156 | 0.29 | air |  |
| 3 | 40.446 | 6.25 | 1.51633 / 64.14 | element 2 |
| 4 | -64.5496 | 0.74 | air |  |
| 5 | -210.8264 | 2.3 | 1.52542 / 55.78 | element 3, asphere |
| 6 | -65.4936 | 0.5 | air |  |
| 7 | 27.0054 | 4.1 | 1.48749 / 70.23 | element 4 |
| 8 | -16.5386 | 1 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -77.348 | 2.8 | 1.51633 / 64.14 | element 5 |
| 11 | -23.8548 | 0.35 | air |  |
| 12 | -58.7499 | 1.4 | 1.53172 / 48.84 | element 6 |
| 13 | infinity | 4.63 | air |  |
| 14 | -13.8173 | 1.72 | 1.713 / 53.87 | element 7 |
| 15 | -467.1398 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -7.7129E-05 | -5.4436E-07 | 8.47E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.97 | mm | 0.116 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 49.72 | mm | 0.199 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 77.22 | mm | 0.309 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.68 | mm | 0.0227 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.87 | mm | 0.107 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 54.95 | mm | 0.22 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
