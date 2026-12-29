# Zoom lens, 6 elements, 32.31 to 121.27 mm, f/4.6 to 10.5

- lens: US6014265A/embodiment-17
- source: US6014265A
- example: Embodiment 17, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 32.31 to 121.27
- f_number: 4.6 to 10.5
- half_field_deg: 33 to 10
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 6 elements
and 2 aspheric surfaces. The focal length is 32.31 to 121.27 mm at f/4.6 to 10.5, with a half field
of 33 to 10 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d7 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 32.31 | 4.6 | 33 | 1.308 | 2.137 | 15.112 | 6.458 |
| 2 | 62.52 | 6.95 | 18.7 | 9.163 | 7.795 | 7.23 | 27.256 |
| 3 | 121.27 | 10.5 | 10 | 16.353 | 13.105 | 1.801 | 63.798 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -39.7441 | 1.8754 | 1.84666 / 23.78 | element 1 |
| 2 | -210.6045 | 0.2946 | air |  |
| 3 | 115.2842 | 2.9875 | 1.48749 / 70.23 | element 2 |
| 4 | -37.5782 | d4 | air |  |
| 5 | 15.6256 | 2.0509 | 1.72825 / 28.46 | element 3 |
| 6 | 26.2181 | 2.5467 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -13.9564 | 1.8289 | 1.80518 / 25.42 | element 4 |
| 9 | -22.6087 | 2.145 | air |  |
| 10 | 59.3377 | 3.882 | 1.51633 / 64.14 | element 5 |
| 11 | -14.5766 | d11 | air | asphere |
| 12 | -13.4744 | 1.8754 | 1.6968 / 55.53 | element 6, asphere |
| 13 | -504.2855 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -2.1382 | 3.1102E-07 | 1.2324E-09 | -6.0277E-11 | 2.099E-13 |
| 12 | -1.7202 | 2.0045E-07 | -1.683E-09 | -5.4279E-13 | 2.1107E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 32.31 | mm | 0.129 | printed | lens table of Embodiment 17 in text.md |
| f_2 | focal length | position 2 | 62.52 | mm | 0.25 | printed | lens table of Embodiment 17 in text.md |
| f_3 | focal length | position 3 | 121.27 | mm | 0.485 | printed | lens table of Embodiment 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
