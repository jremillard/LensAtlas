# Zoom lens, 6 elements, 3 to 8.55 mm, f/3.5 to 5.8

- lens: US8314995B2/table-1
- source: US8314995B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3 to 8.55
- f_number: 3.5 to 5.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Variable power optical system and imaging
apparatus". It has 6 elements and 7 aspheric surfaces. The focal length is 3 to 8.55 mm at f/3.5 to
5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9. The text puts it between the first and the second lens group, and it moves with
  the second.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 3 | 3.5 | 44.6 | 7.467 | 2 | 1.756 |
| 2 | 5.1 | 4.6 | 25.8 | 3.934 | 6.487 | 0.802 |
| 3 | 8.55 | 5.8 | 15.4 | 0.199 | 2.979 | 8.044 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | 1.58913 / 61.25 | element 1 |
| 2 | 3.450 | 1.223 | air | asphere |
| 3 | infinity | 4.303 | 1.74400 / 44.9 | prism, filter or cover glass |
| 4 | infinity | 0.038 | air |  |
| 5 | -56.809 | 0.5 | 1.77250 / 49.62 | element 2 |
| 6 | 9.624 | 0.1 | air |  |
| 7 | 7.518 | 0.998 | 1.84666 / 23.78 | element 3 |
| 8 | 27.936 | d8 | air |  |
| 9 | 3.652 | 2.538 | 1.49700 / 81.61 | element 4, asphere |
| 10 | -4.384 | 0.512 | air | asphere |
| 11 | -98.729 | 0.626 | 1.60641 / 27.21 | element 5, asphere |
| 12 | 4.811 | d12 | air | asphere |
| 13 | infinity | 1.03 | 1.54358 / 55.71 | element 6, asphere |
| 14 | -11.830 | d14 | air | asphere |
| 15 | infinity | 4 | 1.74400 / 44.9 | prism, filter or cover glass |
| 16 | infinity | 0.2 | air |  |
| 17 | infinity | 0.5 | 1.51680 / 64.2 | prism, filter or cover glass |
| 18 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -1.1894E-03 | -6.4623E-06 | -1.6614E-05 |
| 9 | 0 | -2.4657E-03 | -2.7308E-04 | -1.3194E-04 |
| 10 | 0 | 7.4043E-03 | -2.6441E-03 | 5.0486E-05 |
| 11 | 0 | 1.4645E-03 | -3.2565E-03 | -1.887E-04 |
| 12 | 0 | 3.3898E-04 | -8.9082E-04 | -1.3632E-04 |
| 13 | 0 | -1.6818E-03 | -1.3073E-04 | 1.4445E-05 |
| 14 | 0 | -1.7021E-03 | -1.7383E-04 | 1.6983E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3 | mm | 0.012 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.2 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 5.1 | mm | 0.0204 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.2 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 8.55 | mm | 0.0342 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.2 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
