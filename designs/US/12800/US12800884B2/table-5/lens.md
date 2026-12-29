# Camera lens, 4 elements, 18.61 mm

- lens: US12800884B2/table-5
- source: US12800884B2
- example: Table 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.61
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It has 4
elements and 8 aspheric surfaces. The focal length is 18.61 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.9944 | 1.5 | 1.535 / 55.73 | element 1, asphere |
| 2 | 34.539 | 0.6 | air | asphere |
| 3 | infinity | 2.8 | 1.717 / 29.5 |  |
| 4 | infinity | 2.95 | 1.717 / 29.5 |  |
| 5 | infinity | 3 | air |  |
| 6 | -92.422 | 1 | 1.544 / 55.99 | element 2, asphere |
| 7 | -5.4456 | 0.7 | air | stop, asphere |
| 8 | -4.3148 | 1 | 1.639 / 23.49 | element 3, asphere |
| 9 | -6.5954 | 0.5 | air | asphere |
| 10 | -10.0592 | 1 | 1.661 / 20.38 | element 4, asphere |
| 11 | -11.0292 | 10 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 3.5946 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -8.5142E-05 | -4.1968E-07 | -3.8182E-08 | 0 |
| 2 | 0 | 7.4387E-05 | 6.6783E-07 | 1.5635E-07 | 0 |
| 6 | 0 | -2.6865E-05 | 6.4982E-07 | -1.3644E-06 | -5.5745E-07 |
| 7 | 0 | 1.9276E-05 | -7.4418E-07 | 5.3075E-07 | 2.2793E-07 |
| 8 | 0 | 6.45E-05 | 3.0529E-05 | 8.3788E-06 | 2.3205E-06 |
| 9 | 0 | -4.3435E-05 | -8.6537E-06 | 1.3863E-06 | 8.7939E-07 |
| 10 | 0 | 4.5416E-05 | -1.622E-06 | -2.2711E-06 | -3.2509E-07 |
| 11 | 0 | -3.7768E-05 | 2.1799E-06 | 7.336E-07 | -3.6257E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.61 | mm | 0.0744 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 54.175 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 10.594 | mm | 0.0848 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -23.55 | mm | 0.188 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the patent prints ImgH = 7.15 and calls it the height of the imaging plane. The rays in its
  drawings end much closer to the axis, so it is not used as the image height.
