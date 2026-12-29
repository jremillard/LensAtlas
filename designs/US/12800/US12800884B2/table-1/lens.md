# Camera lens, 3 elements, 18.532 mm

- lens: US12800884B2/table-1
- source: US12800884B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.532
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It has 3
elements and 6 aspheric surfaces. The focal length is 18.532 mm.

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
| 1 | 10 | 1.5 | 1.535 / 55.73 | element 1, asphere |
| 2 | 25 | 1 | air | asphere |
| 3 | infinity | 3 | 1.717 / 29.5 |  |
| 4 | infinity | 3.2 | 1.717 / 29.5 |  |
| 5 | infinity | 2.5 | air |  |
| 6 | -90.8444 | 1 | 1.544 / 55.99 | element 2, asphere |
| 7 | -6.921 | 0.7 | air | stop, asphere |
| 8 | -5.3215 | 1 | 1.639 / 23.49 | element 3, asphere |
| 9 | -8.6124 | 10 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 1.5386 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -4.404E-05 | -8.8602E-07 | -1.289E-08 | 0 |
| 2 | 0 | 4.2349E-05 | 8.1645E-07 | 1.0517E-08 | 0 |
| 6 | 0 | -4.7277E-05 | 8.3687E-06 | 1.2894E-06 | -9.2948E-08 |
| 7 | 0 | 1.8401E-05 | -1.0595E-05 | -1.32E-06 | 2.7045E-07 |
| 8 | 0 | -3.2635E-06 | 1.2979E-05 | 1.6545E-06 | -4.161E-07 |
| 9 | 0 | 1.1093E-05 | -7.9085E-06 | -2.8644E-07 | 4.7632E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.532 | mm | 0.0741 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 30.115 | mm | 0.241 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 13.714 | mm | 0.11 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -24.718 | mm | 0.198 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the patent prints ImgH = 7.15 and calls it the height of the imaging plane. The rays in its
  drawings end much closer to the axis, so it is not used as the image height.
