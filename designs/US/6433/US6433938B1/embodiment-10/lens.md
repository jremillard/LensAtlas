# Zoom lens, 12 elements, 28.98 to 145.26 mm, f/4.3 to 7.08

- lens: US6433938B1/embodiment-10
- source: US6433938B1
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.98 to 145.26
- f_number: 4.3 to 7.08
- half_field_deg: 38.2 to 8.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 12 elements and
one aspheric surface. The focal length is 28.98 to 145.26 mm at f/4.3 to 7.08, with a half field of
38.2 to 8.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 28.98 | 4.305 | 38.2 | 0.9 | 18.887 | 9.645 | 38.917841 |
| 2 | 64.745 | 5.665 | 17.9 | 15.936 | 8.656 | 4.176 | 58.655908 |
| 3 | 145.26 | 7.078 | 8.2 | 30.326 | 0.737 | 1.516 | 77.300432 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 148.634 | 2.7 | 1.80518 / 25.42 | element 1 |
| 2 | 54.752 | 6.65 | 1.48749 / 70.23 | element 2 |
| 3 | -261.516 | 0.2 | air |  |
| 4 | 40.877 | 5 | 1.65844 / 50.88 | element 3 |
| 5 | 141.604 | d5 | air |  |
| 6 | 107.49 | 1.5 | 1.7725 / 49.6 | element 4 |
| 7 | 14.845 | 4.5 | air |  |
| 8 | -43.168 | 1.4 | 1.72916 / 54.68 | element 5 |
| 9 | 39.431 | 0.2 | air |  |
| 10 | 27.458 | 3.45 | 1.84666 / 23.78 | element 6 |
| 11 | -82.928 | 0.9 | air |  |
| 12 | -29.851 | 1.45 | 1.7725 / 49.6 | element 7 |
| 13 | -126.325 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 37.913 | 2.8 | 1.48749 / 70.23 | element 8 |
| 16 | -49.81 | 0.2 | air |  |
| 17 | 27.987 | 2.8 | 1.48749 / 70.23 | element 9 |
| 18 | -339.01 | 1.728 | air |  |
| 19 | -36.89 | 1.54 | 1.80809 / 22.76 | element 10 |
| 20 | -325.148 | d20 | air |  |
| 21 | 36.67 | 5 | 1.51633 / 64.14 | element 11 |
| 22 | -37.908 | 6.622 | air |  |
| 23 | -222.149 | 1.7 | 1.75512 / 45.6 | element 12, asphere |
| 24 | 59.83 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | 0 | -3.1468E-05 | -5.8852E-08 | -4.4515E-11 | -2.0747E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.98 | mm | 0.116 | printed | lens table of Embodiment 10 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.918 | mm | 0.156 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 64.745 | mm | 0.259 | printed | lens table of Embodiment 10 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 58.656 | mm | 0.235 | printed | lens table of Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 145.26 | mm | 0.581 | printed | lens table of Embodiment 10 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 77.304 | mm | 0.309 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 16 is printed as 49.81 and taken as -49.81. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.
