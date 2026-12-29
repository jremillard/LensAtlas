# Zoom lens, 17 elements, 28.979 to 290.373 mm, f/4.88 to 7.59

- lens: US6324018B1/embodiment-11
- source: US6324018B1
- example: Embodiment 11, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.979 to 290.373
- f_number: 4.88 to 7.59
- half_field_deg: 38.3 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 17 elements and
one aspheric surface. The focal length is 28.979 to 290.373 mm at f/4.88 to 7.59, with a half field
of 38.3 to 4.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d21 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 28.979 | 4.877 | 38.3 | 0.901 | 23.449 | 21.049 | 39.538064 |
| 2 | 90.62 | 6.546 | 13.1 | 20.727 | 9.723 | 7.559 | 89.10617 |
| 3 | 290.373 | 7.592 | 4.2 | 37.912 | 1.3 | 0.9 | 180.951035 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.707 | 2.8 | 1.84666 / 23.78 | element 1 |
| 2 | 61.129 | 8.293 | 1.48749 / 70.23 | element 2 |
| 3 | -309.247 | 0.1 | air |  |
| 4 | 44.186 | 6 | 1.48749 / 70.23 | element 3 |
| 5 | 155.661 | d5 | air |  |
| 6 | 206.631 | 1.6 | 1.7725 / 49.6 | element 4 |
| 7 | 17.847 | 5.1 | air |  |
| 8 | -50.115 | 1.3 | 1.7725 / 49.6 | element 5 |
| 9 | 45.347 | 0.1 | air |  |
| 10 | 33.258 | 4.65 | 1.80518 / 25.42 | element 6 |
| 11 | -23.529 | 1 | 1.788 / 47.37 | element 7 |
| 12 | -93.424 | 1.055 | air |  |
| 13 | -33.938 | 1.2 | 1.804 / 46.57 | element 8 |
| 14 | -389.312 | d14 | air |  |
| 15 | infinity | 0.65 | air | stop |
| 16 | 60.767 | 4 | 1.497 / 81.54 | element 9 |
| 17 | -43.384 | 0.12 | air |  |
| 18 | 37.872 | 3.8 | 1.48749 / 70.23 | element 10 |
| 19 | -128.796 | 4.367 | air |  |
| 20 | -41.712 | 1.25 | 1.84666 / 23.78 | element 11 |
| 21 | -355.342 | d21 | air |  |
| 22 | 102.938 | 4.7 | 1.48749 / 70.23 | element 12 |
| 23 | -50 | 1.2 | 1.57501 / 41.5 | element 13 |
| 24 | -57.088 | 3.36 | air |  |
| 25 | -68.395 | 1.65 | 1.7725 / 49.6 | element 14 |
| 26 | -354.201 | 1.2 | air |  |
| 27 | 50.61 | 3.7 | 1.51823 / 58.9 | element 15 |
| 28 | -868.113 | 0.15 | air |  |
| 29 | 43.388 | 5 | 1.54814 / 45.79 | element 16 |
| 30 | -107.625 | 5.223 | air |  |
| 31 | -218.644 | 1.5 | 1.83481 / 42.72 | element 17, asphere |
| 32 | 45.449 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 31 | 0 | -1.1729E-05 | 6.7005E-10 | -2.5767E-11 | 9.7483E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.979 | mm | 0.116 | printed | lens table of Embodiment 11 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.974 | mm | 0.152 | printed | lens table of Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 90.62 | mm | 0.362 | printed | lens table of Embodiment 11 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 80.858 | mm | 0.323 | printed | lens table of Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 290.373 | mm | 1.16 | printed | lens table of Embodiment 11 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 138.073 | mm | 0.552 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints 23.529 for the radius of surface 11. The minus sign is missing: with -23.529 the
  focal length and the image distance fit the printed values at all three positions, with the
  printed sign they are up to 25 % off.
