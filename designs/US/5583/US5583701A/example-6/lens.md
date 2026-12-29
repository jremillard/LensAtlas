# Zoom lens, 16 elements, 35.8 to 101.999 mm, f/2.85

- lens: US5583701A/example-6
- source: US5583701A
- example: Example 6, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.8 to 101.999
- f_number: 2.85
- half_field_deg: 31.14 to 11.97
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 16 elements and
2 aspheric surfaces. The focal length is 35.8 to 101.999 mm at f/2.85, with a half field of 31.14 to
11.97 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 | d23 | d29 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 35.8 | 2.85 | 31.14 | 0.8 | 12.739 | 20.496 | 0.8 | 53.253786 |
| 2 | 60.65 | 2.85 | 19.63 | 9.659 | 6.912 | 10.541 | 20.736 | 53.252207 |
| 3 | 101.999 | 2.85 | 11.97 | 16.997 | 1.05 | 0.85 | 38.648 | 53.249801 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 407.4968 | 1.7 | 1.84666 / 23.88 | element 1 |
| 2 | 54.0904 | 0.5737 | air |  |
| 3 | 54.8839 | 9.4 | 1.7352 / 41.08 | element 2 |
| 4 | -153.0809 | 0.11 | air |  |
| 5 | 37.2885 | 5.6 | 1.603 / 65.48 | element 3 |
| 6 | 95.9759 | d6 | air |  |
| 7 | 108.8229 | 1.5 | 1.735 / 49.82 | element 4 |
| 8 | 21.6404 | 3.9844 | air | asphere |
| 9 | 174.6614 | 1.5 | 1.735 / 49.82 | element 5 |
| 10 | 29.6712 | 0.1019 | air |  |
| 11 | 30.7657 | 3.4 | 1.84666 / 23.88 | element 6 |
| 12 | 79.6799 | 2.8727 | air |  |
| 13 | -33.31 | 1.5 | 1.6779 / 55.33 | element 7 |
| 14 | 105.2171 | 0.1 | air |  |
| 15 | 57.834 | 2.6 | 1.84666 / 23.88 | element 8 |
| 16 | 326.6097 | d16 | air |  |
| 17 | infinity | 1 | air | stop |
| 18 | 112.7208 | 3.4 | 1.7432 / 49.31 | element 9 |
| 19 | -62.9846 | 0.15 | air |  |
| 20 | 54.2677 | 3.6 | 1.7432 / 49.31 | element 10 |
| 21 | 1278.5561 | 3.0497 | air |  |
| 22 | -42.3324 | 1.6 | 1.834 / 37.16 | element 11 |
| 23 | 348.1419 | d23 | air |  |
| 24 | 119.3804 | 3.4 | 1.7432 / 49.31 | element 12 |
| 25 | -208.1547 | 0.3878 | air |  |
| 26 | -179.2366 | 2 | 1.84666 / 23.88 | element 13 |
| 27 | 107.8521 | 0.8866 | air | asphere |
| 28 | 407.6045 | 5.3 | 1.735 / 49.82 | element 14 |
| 29 | -45.5738 | d29 | air |  |
| 30 | 100.3358 | 6.3 | 1.6583 / 57.33 | element 15 |
| 31 | -60.2755 | 1.4097 | air |  |
| 32 | -45.0761 | 1.8 | 1.80518 / 25.43 | element 16 |
| 33 | -92.0081 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -6.1063E-07 | -9.8958E-11 | -4.0601E-11 | 1.8101E-13 |
| 27 | 0 | 5.1348E-07 | -1.2726E-09 | 4.6168E-13 | 2.2092E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.8 | mm | 0.143 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 60.65 | mm | 0.243 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 101.999 | mm | 0.408 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints the half fields of positions 2 and 3 the other way round (11.97 and 19.63
  degrees).
