# Zoom lens, 7 elements, 28.97 to 77.35 mm, f/5.72 to 9.76

- lens: US6597514B2/embodiment-1
- source: US6597514B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.97 to 77.35
- f_number: 5.72 to 9.76
- half_field_deg: 37 to 15.76
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide-angle zoom lens". It has 7 elements
and one aspheric surface. The focal length is 28.97 to 77.35 mm at f/5.72 to 9.76, with a half field
of 37 to 15.76 degrees. The table gives 3 positions.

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
| 1 | 28.97 | 5.72 | 37 | 14.403 | 6.014936 |
| 2 | 48.99 | 7.89 | 24.13 | 6.753 | 26.980988 |
| 3 | 77.35 | 9.76 | 15.76 | 2.695 | 56.677543 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.4457 | 2.34 | 1.834 / 37.16 | element 1 |
| 2 | -2617.0154 | 0.2 | air |  |
| 3 | 35.3601 | 5.3 | 1.51633 / 64.14 | element 2 |
| 4 | -114.6869 | 1.04 | air |  |
| 5 | -106.7032 | 2.3 | 1.52542 / 55.78 | element 3, asphere |
| 6 | -41.9563 | 0.5 | air |  |
| 7 | 25.7257 | 4.1 | 1.48749 / 70.23 | element 4 |
| 8 | -16.5796 | 1 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -57.2854 | 3 | 1.51633 / 64.14 | element 5 |
| 11 | -20.3704 | 0.35 | air |  |
| 12 | -34.046 | 1.4 | 1.53172 / 48.84 | element 6 |
| 13 | -72.9473 | 4.1 | air |  |
| 14 | -13.4098 | 1.72 | 1.713 / 53.87 | element 7 |
| 15 | -449.2453 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -8.5128E-05 | -4.1599E-07 | -2.9008E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.97 | mm | 0.116 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 48.99 | mm | 0.196 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 77.35 | mm | 0.309 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.015 | mm | 0.0241 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.98 | mm | 0.108 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 56.677 | mm | 0.227 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
