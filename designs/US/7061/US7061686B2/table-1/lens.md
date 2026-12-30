# Zoom lens, 9 elements, 6.39 to 27.16 mm, f/2.88 to 4.57

- lens: US7061686B2/table-1
- source: US7061686B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.39 to 27.16
- f_number: 2.88 to 4.57
- half_field_deg: 37.6 to 9.56
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length lens system". It has 9
elements and 3 aspheric surfaces. The focal length is 6.39 to 27.16 mm at f/2.88 to 4.57, with a
half field of 37.6 to 9.56 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 6.39 | 2.88 | 37.605 | 0.7 | 12.668 | 6.2413 | 6.030425 |
| 2 | 14.4 | 4.07 | 17.745 | 10.3807 | 3.6276 | 11.1178 | 7.701683 |
| 3 | 27.16 | 4.57 | 9.56 | 17.4976 | 0.5852 | 21.0512 | 6.030177 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.2543 | 0.9 | 1.84666 / 23.78 | element 1 |
| 2 | 26.049 | 2.8 | 1.755 / 52.32 | element 2 |
| 3 | -1909.4996 | d3 | air |  |
| 4 | 37.9055 | 1 | 1.7945 / 45.4 | element 3 |
| 5 | 7.0398 | 2.45 | air | asphere |
| 6 | -61.1984 | 0.7 | 1.7725 / 49.61 | element 4 |
| 7 | 10.3694 | 1.2 | air |  |
| 8 | 11.9637 | 1.8 | 1.84666 / 23.78 | element 5 |
| 9 | 134.7168 | d9 | air |  |
| 10 | infinity | 2 | air | stop |
| 11 | 5.3928 | 2.25 | 1.72916 / 54.66 | element 6 |
| 12 | -42.5477 | 0.8 | air |  |
| 13 | -16.5589 | 0.65 | 1.80809 / 22.76 | element 7 |
| 14 | 13.3606 | 0.45 | air |  |
| 15 | -12.4508 | 0.9 | 1.7945 / 45.4 | element 8, asphere |
| 16 | -11.0987 | d16 | air | asphere |
| 17 | 12.3487 | 2.3 | 1.497 / 81.61 | element 9 |
| 18 | -9944.9996 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -3.5765 | 1.1581E-03 | -9.55E-06 | 2.2307E-08 | 4.0283E-09 |
| 15 | 7.117 | 7.3841E-04 | 3.9143E-04 | -1.0685E-05 | -3.0515E-08 |
| 16 | -10 | 7.9978E-04 | 4.2205E-04 | -1.0964E-05 | 1.0713E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.39 | mm | 0.0256 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.0304 | mm | 0.0241 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 14.4 | mm | 0.0576 | printed | lens table of Table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 7.7015 | mm | 0.0308 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 27.16 | mm | 0.109 | printed | lens table of Table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 6.0299 | mm | 0.0241 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
