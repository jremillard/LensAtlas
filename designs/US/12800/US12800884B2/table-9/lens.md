# Camera lens, 6 elements, 17 mm

- lens: US12800884B2/table-9
- source: US12800884B2
- example: Table 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17
- f_number: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It has 6
elements and 12 aspheric surfaces. The focal length is 17 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 7.15.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.9396 | 0.3 | 1.535 / 55.73 | element 1, asphere |
| 2 | 6.5278 | 0.2473 | air | asphere |
| 3 | 7.5817 | 0.3 | 1.639 / 23.49 | element 2, asphere |
| 4 | 5.1562 | 0.1692 | air | asphere |
| 5 | 4.9781 | 1.0835 | 1.535 / 55.73 | element 3, asphere |
| 6 | 28.0028 | 0.4 | air | asphere |
| 7 | infinity | 2.3 | 1.717 / 29.5 |  |
| 8 | infinity | 2.6 | 1.717 / 29.5 |  |
| 9 | infinity | 1.5 | air |  |
| 10 | 4.4324 | 0.5 | 1.544 / 55.99 | element 4, asphere |
| 11 | 6.8425 | 0.3 | air | stop, asphere |
| 12 | 3.3432 | 0.5 | 1.639 / 23.49 | element 5, asphere |
| 13 | 2.4215 | 0.5 | air | asphere |
| 14 | 3.0382 | 0.7 | 1.639 / 23.49 | element 6, asphere |
| 15 | 2.8618 | 4 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 4.129 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.7349E-05 | 3.9811E-06 | 2.0718E-07 | 1.375E-08 |
| 2 | 0 | 4.4202E-05 | -3.5396E-06 | -2.4412E-07 | -1.4705E-08 |
| 3 | 0 | 6.8457E-06 | 1.3726E-06 | 4.9963E-08 | 1.7244E-09 |
| 4 | 0 | 1.1637E-05 | 1.4177E-06 | 6.2764E-08 | 9.9268E-09 |
| 5 | 0 | -7.7969E-06 | -7.676E-06 | -3.5121E-07 | -2.7709E-08 |
| 6 | 0 | -3.7344E-05 | 1.1286E-05 | 4.3633E-07 | 1.9049E-08 |
| 10 | 0 | -1.0734E-04 | 4.4178E-05 | 6.4693E-05 | 3.5935E-05 |
| 11 | 0 | 2.644E-04 | 1.0076E-05 | 7.852E-05 | 6.0939E-05 |
| 12 | 0 | 2.1221E-04 | 1.3926E-04 | -3.9247E-05 | -8.0228E-06 |
| 13 | 0 | -1.0163E-04 | 1.3319E-04 | 1.2722E-04 | -1.0935E-04 |
| 14 | 0 | -2.2756E-04 | -4.3703E-04 | -1.3238E-04 | 4.3058E-05 |
| 15 | 0 | -9.8133E-04 | -1.2161E-03 | -2.3425E-04 | 7.1905E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17 | mm | 0.068 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -275.69 | mm | 2.21 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -26.494 | mm | 0.212 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.138 | mm | 0.0891 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the text prints this height.
