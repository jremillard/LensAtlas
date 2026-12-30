# Wide-angle lens, 5 elements, 2.76 mm, f/2.8

- lens: US8792185B2/example-10
- source: US8792185B2
- example: Example 10, TABLE-US-00028 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.76
- f_number: 2.8
- half_field_deg: 49.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Image lens system". It has 5
elements and 10 aspheric surfaces. The focal length is 2.76 mm at f/2.8, with a half field of 49.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Half field: 49.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 152.905 | 0.8 | 1.544 / 55.9 | element 1, asphere |
| 2 | 2.824 | 4.266 | air | asphere |
| 3 | 1.999 | 0.893 | 1.566 / 61.1 | element 2, asphere |
| 4 | 14.068 | 0.729 | air | asphere |
| 5 | infinity | 0.66 | air | stop |
| 6 | 14.473 | 0.463 | 1.634 / 23.8 | element 3, asphere |
| 7 | 2.455 | 0.093 | air | asphere |
| 8 | 5.904 | 1.758 | 1.566 / 61.1 | element 4, asphere |
| 9 | -1.665 | 0.1 | air | asphere |
| 10 | 1.909 | 0.4 | 1.634 / 23.8 | element 5, asphere |
| 11 | 1.143 | 1.2 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 | filter or cover glass |
| 13 | infinity | 0.799 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 20 | -1.1767E-04 | 1.2833E-06 | 0 | 0 | 0 | 0 |
| 2 | -0.43015 | -1.8196E-03 | -5.2179E-05 | -1.2811E-05 | 0 | 0 | 0 |
| 3 | -0.21003 | -3.3061E-04 | -3.9546E-04 | -3.0942E-04 | -4.4022E-05 | 0 | 0 |
| 4 | 11.264 | 1.7346E-03 | -3.9254E-03 | 1.0395E-03 | -9.8155E-05 | 0 | 0 |
| 6 | 3 | -1.3538E-01 | 5.7428E-02 | -9.6806E-02 | 8.3972E-02 | -2.8605E-02 | -4.1125E-03 |
| 7 | -14.786 | 2.7012E-03 | -3.2943E-02 | 2.513E-02 | -8.1186E-03 | 8.4702E-04 | 0 |
| 8 | 10.201 | 1.9689E-03 | -8.4398E-03 | 2.8277E-03 | -8.1477E-04 | 2.0382E-05 | 0 |
| 9 | -2.496 | 5.5701E-03 | -1.5904E-02 | 5.6699E-03 | -3.6829E-04 | -2.7279E-04 | 4.7951E-05 |
| 10 | -8.0675 | -3.3842E-02 | -4.5293E-04 | 3.1839E-03 | -8.8013E-04 | 7.7073E-05 | 0 |
| 11 | -4.0474 | -4.4111E-02 | 1.0767E-02 | -1.5507E-03 | 1.0275E-04 | -4.181E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.76 | mm | 0.011 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
