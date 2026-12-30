# Camera lens, 9 elements, 1 mm, f/2.17

- lens: US10564404B2/table-17
- source: US10564404B2
- example: Table 17, TABLE-US-00017 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.17
- half_field_deg: 97.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and electronic
apparatus including the same". It has 9 elements and 6 aspheric surfaces. The focal length is 1 mm
at f/2.17, with a half field of 97.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number 2.17 (focal length divided by entrance pupil diameter).
- Half field: 97.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.172 | 1.66 | 1.51680 / 64.2 | element 1 |
| 2 | 11.448 | 1.38 | air |  |
| 3 | 13.525 | 1.46 | 1.83481 / 42.7 | element 2 |
| 4 | 3.780 | 2.37 | air |  |
| 5 | -10.864 | 0.59 | 1.73905 / 49.0 | element 3, asphere |
| 6 | 3.060 | 1.72 | air | asphere |
| 7 | -3.724 | 0.55 | 1.49700 / 81.6 | element 4 |
| 8 | 7.557 | 0.32 | air |  |
| 9 | 3.807 | 1.93 | 1.80470 / 40.9 | element 5, asphere |
| 10 | -6.872 | 0.28 | air | asphere |
| 11 | infinity | 5.52 | 2.00069 / 25.5 | element 6 |
| 12 | infinity | 0.76 | air | stop |
| 13 | 4.840 | 1.82 | 1.72916 / 54.7 | element 7 |
| 14 | -2.759 | 0.48 | 1.84666 / 23.8 | element 8 |
| 15 | 6.591 | 0.19 | air |  |
| 16 | 3.668 | 2.23 | 1.68946 / 52.7 | element 9, asphere |
| 17 | -3.480 | 0.85 | air | asphere |
| 18 | infinity | 0.3 | 1.51680 / 64.2 | filter or cover glass |
| 19 | infinity | 0.3 | air |  |
| 20 | infinity | 0.5 | 1.51680 / 64.2 | filter or cover glass |
| 21 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | 1.26753E-02 | -2.694042E-03 | 3.435277E-04 | -2.269133E-05 | 6.097231E-07 |
| 6 | 0.508013 | -2.116811E-04 | 4.683411E-04 | -1.620635E-03 | 3.962316E-04 | -3.572389E-05 |
| 9 | 0 | -5.921841E-03 | 3.272198E-04 | -9.159826E-05 | 8.775424E-06 | -4.019E-07 |
| 10 | 0 | 1.583485E-03 | 2.69517E-04 | -1.174697E-04 | 1.640111E-05 | -8.833155E-07 |
| 16 | 0 | -1.087532E-02 | 2.683186E-03 | -6.346689E-04 | 7.804992E-05 | -5.080364E-06 |
| 17 | 0 | 7.62178E-03 | 2.248384E-04 | 1.835027E-04 | -5.431645E-06 | -6.679681E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.00572 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
